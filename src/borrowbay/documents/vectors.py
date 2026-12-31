"""The stored vectors of the passages and the exact search in them (C-13)."""

import hashlib
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

from borrowbay.documents.files import complete_file
from borrowbay.documents.library import IndexedPassage

FILE_NAME = "vectors.npz"
DIMENSION = 1024
MAX_FOUND = 30

type Vectors = NDArray[np.float16]


@dataclass(frozen=True, slots=True)
class StoredVectors:
    model: str
    provider: str
    hashes: tuple[str, ...]  # of the indexed texts, one for each row
    vectors: Vectors

    @property
    def key(self) -> tuple[str, str, tuple[str, ...]]:
        """The same for two files that have a vector for the same texts."""
        return self.model, self.provider, self.hashes

    def usable(self, model: str | None) -> dict[str, Vectors]:
        """The good vectors of this model by the hash of their text."""
        if model != self.model or self.vectors.shape[1] != DIMENSION:
            return {}
        is_good = np.isfinite(self.vectors).all(axis=1) & self.vectors.any(axis=1)
        rows = zip(self.hashes, self.vectors, is_good, strict=True)
        return {text_hash: vector for text_hash, vector, good in rows if good}


NO_VECTORS = StoredVectors("", "", (), np.zeros((0, DIMENSION), np.float16))


def hash_of(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def normalized(values: Sequence[float]) -> NDArray[np.float64]:
    vector = np.asarray(values, np.float64)
    if vector.shape != (DIMENSION,) or not np.isfinite(vector).all():
        raise ValueError(f"a vector has {DIMENSION} finite values")
    if not vector.any():
        raise ValueError("a vector of zeros has no direction")
    vector = vector / np.abs(vector).max()  # so that no square is too large
    normal: NDArray[np.float64] = vector / np.linalg.norm(vector)
    return normal


def read_vectors(file: Path) -> StoredVectors:
    """A file that cannot be read has no vector. No object in it is unpacked."""
    try:
        with file.open("rb") as opened, np.load(opened, allow_pickle=False) as arrays:
            return _checked({name: arrays[name] for name in arrays.files})
    except Exception:  # noqa: BLE001 - damage has many types, also MemoryError
        return NO_VECTORS


def _checked(arrays: dict[str, Any]) -> StoredVectors:
    vectors, hashes = arrays["vectors"], arrays["hashes"]
    if vectors.dtype != np.float16 or hashes.dtype.kind != "S":
        raise ValueError("another type")
    if vectors.ndim != 2 or hashes.shape != vectors.shape[:1]:
        raise ValueError("another shape")
    return StoredVectors(
        model=arrays["model"].item(),
        provider=arrays["provider"].item(),
        hashes=tuple(item.decode() for item in hashes.tolist()),
        vectors=vectors,
    )


def write_vectors(file: Path, stored: StoredVectors) -> None:
    try:
        _write(file, stored)
    except OSError:
        # Another build can end first, and then it removes the file of this one.
        # Its file is as good, if it has a usable vector for each of the same texts.
        found = read_vectors(file)
        is_complete = found.usable(stored.model).keys() == set(stored.hashes)
        if found.key != stored.key or not is_complete:
            raise


def _write(file: Path, stored: StoredVectors) -> None:
    with complete_file(file) as unfinished, unfinished.open("wb") as opened:
        np.savez(
            opened,
            vectors=stored.vectors,
            hashes=np.array([item.encode() for item in stored.hashes], "S64"),
            model=np.array(stored.model),
            provider=np.array(stored.provider),
            dimension=np.array(DIMENSION),
        )


class VectorIndex:
    """The passages that have a usable vector, in the order of their IDs."""

    def __init__(
        self,
        passages: Sequence[IndexedPassage],
        stored: StoredVectors,
        model: str | None,
    ) -> None:
        usable = stored.usable(model)
        found = {
            item.passage.passage_id: text_hash
            for item in passages
            if (text_hash := hash_of(item.indexed_text)) in usable
        }
        self._ids = sorted(found)
        used = set(found.values())
        self.usable = len(found)
        self.unused = sum(text_hash not in used for text_hash in stored.hashes)
        # Each different vector gets one score. The same sum at another place in the
        # memory can differ in the last digit, and equal vectors need equal scores.
        rows = [usable[found[passage_id]] for passage_id in self._ids]
        unique, self._row_of = np.unique(
            np.array(rows, np.float16).reshape(-1, DIMENSION),
            axis=0,
            return_inverse=True,
        )
        self._rows = unique.astype(np.float64)
        self._lengths = np.sqrt((self._rows**2).sum(axis=1))

    def search(self, vector: Sequence[float]) -> list[str]:
        """The IDs of the nearest passages by cosine, best first."""
        scores = self._rows @ normalized(vector) / self._lengths
        order = np.argsort(-scores[self._row_of], kind="stable")[:MAX_FOUND]
        return [self._ids[row] for row in order]
