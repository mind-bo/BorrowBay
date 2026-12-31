"""The file of the vectors, how it is built, and the exact search (C-13)."""

import hashlib
import math
import os
import random
import subprocess
import sys
import time
import zipfile
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
import pytest

from borrowbay.documents.library import IndexedPassage, with_heading
from borrowbay.documents.retrieval import RetrievalServiceFailure
from borrowbay.documents.vectors import MAX_FOUND, VectorIndex, read_vectors
from tests.support.library import passage
from tests.support.vectors import (
    MODEL,
    PROVIDER,
    ScriptedEmbedder,
    build,
    by_words,
    direction,
)

ROOT = Path(__file__).parents[2]
VECTOR_OF = by_words({"drum": (1, 0), "glove": (0, 1), "boot": (0.6, 0.8)})


def indexed(**texts: str) -> list[IndexedPassage]:
    return [with_heading(passage(name, text)) for name, text in texts.items()]


PASSAGES = indexed(D1="A drum.", D2="A glove.", D3="A boot.")


@pytest.fixture
def file(tmp_path: Path) -> Path:
    return tmp_path / "vectors.npz"


@pytest.fixture
def embedder() -> ScriptedEmbedder:
    return ScriptedEmbedder(VECTOR_OF)


def content(file: Path) -> dict[str, Any]:
    with np.load(file, allow_pickle=False) as stored:
        return {name: stored[name] for name in stored.files}


def change(file: Path, **changes: Any) -> None:
    np.savez(file, **(content(file) | changes))


def index_of(
    file: Path, passages: list[IndexedPassage] = PASSAGES, model: str | None = MODEL
) -> VectorIndex:
    return VectorIndex(passages, read_vectors(file), model)


# The file


@pytest.mark.task("ENB-15", "BR-47")
def test_file_has_one_vector_for_each_passage(file: Path) -> None:
    long = ScriptedEmbedder(lambda text: [30 * value for value in VECTOR_OF(text)])

    assert build(file, PASSAGES, long) == 3

    stored = content(file)
    assert stored["vectors"].dtype == np.float16
    assert stored["vectors"].shape == (3, 1024)
    assert stored["vectors"][:, :2].tolist() == [
        [1, 0],
        [0, 1],
        [float(np.float16(0.6)), float(np.float16(0.8))],
    ]
    assert [name.decode() for name in stored["hashes"].tolist()] == [
        hashlib.sha256(item.indexed_text.encode()).hexdigest() for item in PASSAGES
    ]
    assert str(stored["model"]) == MODEL
    assert str(stored["provider"]) == PROVIDER
    assert int(stored["dimension"]) == 1024
    assert long.calls == [[item.indexed_text for item in PASSAGES]]


@pytest.mark.task("ENB-15")
def test_second_build_makes_no_request_and_the_same_bytes(
    file: Path, embedder: ScriptedEmbedder, tmp_path: Path
) -> None:
    build(file, PASSAGES, embedder)
    before, status = file.read_bytes(), file.stat()
    embedder.calls.clear()

    assert build(file, PASSAGES, embedder) == 0

    assert embedder.calls == []
    assert file.read_bytes() == before
    assert (file.stat().st_ino, file.stat().st_mtime_ns) == (
        status.st_ino,
        status.st_mtime_ns,
    )
    build(tmp_path / "other.npz", PASSAGES, embedder)
    assert (tmp_path / "other.npz").read_bytes() == before


@pytest.mark.task("ENB-15")
def test_only_changed_texts_are_asked_for(
    file: Path, embedder: ScriptedEmbedder, tmp_path: Path
) -> None:
    build(file, PASSAGES, embedder)
    embedder.calls.clear()
    changed = indexed(D0="A glove.", D1="A drum.", D3="A drum and more.")

    assert build(file, changed, embedder) == 2

    assert embedder.calls == [[changed[0].indexed_text, changed[2].indexed_text]]
    build(tmp_path / "new.npz", changed, embedder)
    assert file.read_bytes() == (tmp_path / "new.npz").read_bytes()


@pytest.mark.task("ENB-15")
def test_removed_passage_leaves_the_file_without_a_request(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    build(file, PASSAGES, embedder)
    embedder.calls.clear()

    assert build(file, PASSAGES[1:], embedder) == 0

    assert embedder.calls == []
    assert len(content(file)["hashes"]) == 2


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize(
    ("model", "provider"),
    [("invented/other", PROVIDER), (MODEL, "other-host"), (MODEL, None)],
)
def test_other_model_or_provider_makes_all_vectors_new(
    file: Path, embedder: ScriptedEmbedder, model: str, provider: str | None
) -> None:
    build(file, PASSAGES, embedder)

    assert build(file, PASSAGES, embedder, model, provider) == 3

    stored = content(file)
    assert (str(stored["model"]), str(stored["provider"])) == (model, provider or "")


@pytest.mark.task("ENB-15")
def test_at_most_32_texts_are_in_one_request(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    passages = indexed(**{f"D{number:02}": f"drum {number}" for number in range(70)})

    assert build(file, passages, embedder) == 70

    assert [len(texts) for texts in embedder.calls] == [32, 32, 6]
    asked = [text for texts in embedder.calls for text in texts]
    assert asked == [item.indexed_text for item in passages]


@pytest.mark.task("ENB-15")
def test_equal_texts_are_asked_for_one_time(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    twin = [IndexedPassage(passage(name, "x"), "A drum.") for name in ("D1", "D2")]

    assert build(file, twin, embedder) == 1

    assert embedder.calls == [["A drum."]]
    assert index_of(file, twin).search(direction(1)) == ["D1", "D2"]


FAULTS: dict[str, Callable[[str], Any]] = {
    "another dimension": lambda _: (1.0, 0.0),
    "NaN": lambda _: direction(float("nan")),
    "infinity": lambda _: direction(float("inf")),
    "zero": lambda _: direction(),
}


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("fault", [*FAULTS, "failure"])
def test_failed_build_leaves_the_old_file(file: Path, fault: str) -> None:
    build(file, PASSAGES, ScriptedEmbedder(VECTOR_OF))
    before = file.read_bytes()
    more = indexed(**{f"D{number:02}": f"glove {number}" for number in range(40)})
    embedder = ScriptedEmbedder(VECTOR_OF, fails_at=2)
    if fault != "failure":
        embedder = ScriptedEmbedder(FAULTS[fault])

    with pytest.raises(RetrievalServiceFailure):
        build(file, more, embedder)

    assert file.read_bytes() == before
    assert list(file.parent.iterdir()) == [file]


@pytest.mark.task("ENB-15")
def test_wrong_number_of_vectors_is_a_failure(file: Path) -> None:
    class Short(ScriptedEmbedder):
        async def embed(self, texts: Any) -> Any:
            return (await super().embed(texts))[1:]

    with pytest.raises(RetrievalServiceFailure):
        build(file, PASSAGES, Short(VECTOR_OF))
    assert not file.exists()


@pytest.mark.task("ENB-15")
def test_file_that_cannot_be_replaced_stays(
    file: Path, embedder: ScriptedEmbedder, monkeypatch: pytest.MonkeyPatch
) -> None:
    build(file, PASSAGES, embedder)
    before = file.read_bytes()

    def refused(source: Path, target: Path) -> Path:
        with np.load(source) as complete:
            assert len(complete["hashes"]) == 2
        raise PermissionError(f"{source} {target}")

    monkeypatch.setattr(Path, "replace", refused)

    with pytest.raises(PermissionError):
        build(file, PASSAGES[1:], embedder)
    assert file.read_bytes() == before
    assert list(file.parent.iterdir()) == [file]


def after_another_build(
    monkeypatch: pytest.MonkeyPatch,
    file: Path,
    passages: list[IndexedPassage],
    provider: str = PROVIDER,
) -> None:
    """Another build ends, and cleans up, before the next one can end."""
    replace = Path.replace

    def late(source: Path, target: Path) -> Path:
        monkeypatch.setattr(Path, "replace", replace)
        with ThreadPoolExecutor(1) as other:  # this thread has an event loop
            embedder = ScriptedEmbedder(VECTOR_OF)
            other.submit(build, file, passages, embedder, provider=provider).result()
        assert not source.exists()
        return replace(source, target)

    monkeypatch.setattr(Path, "replace", late)


@pytest.mark.task("ENB-15")
def test_other_build_of_the_same_vectors_is_enough(
    file: Path, embedder: ScriptedEmbedder, monkeypatch: pytest.MonkeyPatch
) -> None:
    after_another_build(monkeypatch, file, PASSAGES)

    assert build(file, PASSAGES, embedder) == 3

    assert index_of(file).usable == 3
    assert list(file.parent.iterdir()) == [file]


@pytest.mark.task("ENB-15")
def test_other_build_of_other_vectors_is_an_error(
    file: Path, embedder: ScriptedEmbedder, monkeypatch: pytest.MonkeyPatch
) -> None:
    after_another_build(monkeypatch, file, PASSAGES[1:])

    with pytest.raises(OSError, match=r"vectors\.npz"):
        build(file, PASSAGES, embedder)

    assert len(content(file)["hashes"]) == 2


@pytest.mark.task("ENB-15")
def test_other_build_at_another_provider_is_an_error(
    file: Path, embedder: ScriptedEmbedder, monkeypatch: pytest.MonkeyPatch
) -> None:
    after_another_build(monkeypatch, file, PASSAGES, provider="invented-host/int8")

    with pytest.raises(OSError, match=r"vectors\.npz"):
        build(file, PASSAGES, embedder)

    assert str(content(file)["provider"]) == "invented-host/int8"


KILLED = """
import os, sys
from pathlib import Path
from tests.integration.test_vectors import PASSAGES, VECTOR_OF
from tests.support.vectors import ScriptedEmbedder, build

Path.replace = lambda *_: os._exit(9)
build(Path(sys.argv[1]), PASSAGES[1:], ScriptedEmbedder(VECTOR_OF))
"""


@pytest.mark.task("ENB-15")
def test_killed_build_leaves_the_old_file_and_the_next_one_cleans_up(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    build(file, PASSAGES, embedder)
    before = file.read_bytes()
    command = [sys.executable, "-c", KILLED, str(file)]

    result = subprocess.run(command, cwd=ROOT, check=False)  # noqa: S603

    assert result.returncode == 9
    assert file.read_bytes() == before
    assert len(list(file.parent.iterdir())) == 2
    build(file, PASSAGES[1:], embedder)
    assert list(file.parent.iterdir()) == [file]


# Vectors that cannot be used


def cut(file: Path) -> None:
    file.write_bytes(file.read_bytes()[:3000])


def write(content: bytes) -> Callable[[Path], None]:
    def harm(file: Path) -> None:
        file.write_bytes(content)

    return harm


def folder(file: Path) -> None:
    file.unlink()
    file.mkdir()


def flip_bytes(file: Path) -> None:
    damaged = bytearray(file.read_bytes())
    damaged[1000:1100] = b"\xff" * 100
    file.write_bytes(damaged)


def no_member(file: Path) -> None:
    with zipfile.ZipFile(file, "w") as archive:
        archive.writestr("vectors.npy", b"not an array")


def huge_member(file: Path) -> None:
    head = b"{'descr': '<f2', 'fortran_order': False, 'shape': (9999999999999, 1024)}"
    head = head.ljust(117) + b"\n"
    with zipfile.ZipFile(file, "w") as archive:
        for name in ("vectors", "hashes", "model", "provider", "dimension"):
            data = b"\x93NUMPY\x01\x00" + len(head).to_bytes(2, "little") + head
            archive.writestr(f"{name}.npy", data)


class Planted:
    def __reduce__(self) -> tuple[Any, ...]:
        return (os.mkdir, ("planted",))


def with_pickle(name: str) -> Callable[[Path], None]:
    def harm(file: Path) -> None:
        value = np.array([Planted()] * 3, dtype=object)
        np.savez(file, allow_pickle=True, **(content(file) | {name: value}))

    return harm


UNREADABLE: dict[str, Callable[[Path], None]] = {
    "absent": Path.unlink,
    "empty": write(b""),
    "no archive": write(b"no vectors"),
    "a folder": folder,
    "cut": cut,
    "damaged": flip_bytes,
    "no array": no_member,
    "huge": huge_member,
    "vectors with code": with_pickle("vectors"),
    "hashes with code": with_pickle("hashes"),
    "model with code": with_pickle("model"),
    "vectors as text": lambda file: change(file, vectors=np.array(["x"] * 3)),
    "vectors as float32": lambda file: change(
        file, vectors=content(file)["vectors"].astype(np.float32)
    ),
    "one row": lambda file: change(file, vectors=content(file)["vectors"][0]),
    "fewer hashes": lambda file: change(file, hashes=content(file)["hashes"][:2]),
    "hashes as numbers": lambda file: change(file, hashes=np.arange(3)),
    "several models": lambda file: change(file, model=np.array([MODEL, MODEL])),
    "no vectors": lambda file: change(
        file,
        vectors=np.zeros((0, 1024), np.float16),
        hashes=np.array([], dtype="S64"),
    ),
}


@pytest.mark.ac("AC-026-08")
@pytest.mark.parametrize("harm", UNREADABLE)
def test_file_that_cannot_be_read_has_no_vector(
    file: Path, embedder: ScriptedEmbedder, harm: str
) -> None:
    build(file, PASSAGES, embedder)
    UNREADABLE[harm](file)

    index = index_of(file)

    assert (index.usable, index.unused) == (0, 0)
    assert index.search(direction(1)) == []
    assert not Path("planted").exists()


@pytest.mark.task("ENB-15")
@pytest.mark.parametrize("harm", sorted(set(UNREADABLE) - {"a folder"}))
def test_file_that_cannot_be_read_is_built_again(
    file: Path, embedder: ScriptedEmbedder, harm: str
) -> None:
    build(file, PASSAGES, embedder)
    before = file.read_bytes()
    UNREADABLE[harm](file)

    assert build(file, PASSAGES, embedder) == 3
    assert file.read_bytes() == before


def with_row(row: int, values: Any) -> Callable[[Path], None]:
    def harm(file: Path) -> None:
        vectors = content(file)["vectors"]
        vectors[row] = values
        change(file, vectors=vectors)

    return harm


@pytest.mark.ac("AC-026-08")
@pytest.mark.parametrize(
    "harm",
    [
        with_row(0, float("nan")),
        with_row(0, direction(float("nan"), 1)),
        with_row(0, direction(float("inf"), 1)),
        with_row(0, 0),
    ],
)
def test_one_wrong_vector_is_not_used_and_built_again(
    file: Path, embedder: ScriptedEmbedder, harm: Callable[[Path], None]
) -> None:
    build(file, PASSAGES, embedder)
    before = file.read_bytes()
    harm(file)

    index = index_of(file)

    assert (index.usable, index.unused) == (2, 1)
    assert index.search(direction(1)) == ["D3", "D2"]
    assert build(file, PASSAGES, embedder) == 1
    assert file.read_bytes() == before


@pytest.mark.task("ENB-15")
def test_wrong_vector_that_cannot_be_replaced_is_an_error(
    file: Path, embedder: ScriptedEmbedder, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The old file is for the same texts, but no other build made it good."""
    build(file, PASSAGES, embedder)
    with_row(0, float("nan"))(file)
    before = file.read_bytes()

    def disk_is_full(source: Path, target: Path) -> Path:
        raise OSError(f"No space left: {source} {target}")

    monkeypatch.setattr(Path, "replace", disk_is_full)

    with pytest.raises(OSError, match="No space left"):
        build(file, PASSAGES, embedder)
    assert file.read_bytes() == before


@pytest.mark.ac("AC-026-08")
def test_vector_of_another_text_is_not_used(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    build(file, PASSAGES, embedder)
    changed = indexed(D1="A drum of today.", D2="A glove.", D4="A new drum.")

    index = index_of(file, changed)

    assert (index.usable, index.unused) == (1, 2)
    assert index.search(direction(1)) == ["D2"]


@pytest.mark.ac("AC-026-08")
@pytest.mark.parametrize("model", ["invented/other", None, ""])
def test_vector_of_another_model_is_not_used(
    file: Path, embedder: ScriptedEmbedder, model: str | None
) -> None:
    build(file, PASSAGES, embedder)

    index = index_of(file, model=model)

    assert (index.usable, index.unused) == (0, 3)
    assert index.search(direction(1)) == []


@pytest.mark.ac("AC-026-08")
@pytest.mark.parametrize("dimension", [512, 1025])
def test_vector_of_another_dimension_is_not_used(
    file: Path, embedder: ScriptedEmbedder, dimension: int
) -> None:
    build(file, PASSAGES, embedder)
    vectors = np.ones((3, dimension), np.float16)
    change(file, vectors=vectors, dimension=dimension)

    index = index_of(file)

    assert (index.usable, index.unused) == (0, 3)


# The search


@pytest.mark.ac("AC-026-05")
def test_nearest_direction_is_first(file: Path, embedder: ScriptedEmbedder) -> None:
    build(file, PASSAGES, embedder)
    index = index_of(file)

    assert index.search(direction(1, 0.1)) == ["D1", "D3", "D2"]
    assert index.search(direction(0.001, 0.01)) == ["D2", "D3", "D1"]
    assert index.search(direction(-1e200, -1e199)) == ["D2", "D3", "D1"]


@pytest.mark.ac("AC-026-05")
def test_length_of_a_stored_vector_does_not_count(
    file: Path, embedder: ScriptedEmbedder
) -> None:
    build(file, PASSAGES, embedder)
    with_row(1, direction(0, 9))(file)

    assert index_of(file).search(direction(1, 0.9)) == ["D3", "D1", "D2"]


@pytest.mark.ac("AC-026-05")
@pytest.mark.parametrize("wrong", FAULTS)
def test_vector_that_has_no_direction_is_refused(
    file: Path, embedder: ScriptedEmbedder, wrong: str
) -> None:
    build(file, PASSAGES, embedder)

    with pytest.raises(ValueError, match="vector"):
        index_of(file).search(FAULTS[wrong](""))


def noise(generator: random.Random) -> list[float]:
    return [generator.gauss() for _ in range(1024)]


@pytest.mark.ac("AC-026-05")
def test_equal_vectors_are_in_the_order_of_the_ids_wherever_they_stand(
    file: Path,
) -> None:
    generator = random.Random(3)  # noqa: S311
    names = [f"D{number:03}" for number in range(206)]
    equal = names[2::7]  # also the last one, which numpy adds up in another way
    same = noise(generator)
    others = {name: noise(generator) for name in names if name not in equal}
    generator.shuffle(names)
    passages = [IndexedPassage(passage(name, "x"), name) for name in names]
    build(file, passages, ScriptedEmbedder(lambda name: others.get(name, same)))

    index = index_of(file, passages)

    # A sum of rounded products would differ for some of these questions.
    for _ in range(20):
        near = [value + generator.gauss(0, 0.1) for value in same]
        assert index.search(near) == equal
    assert len(equal) == MAX_FOUND == 30


@pytest.mark.ac("AC-026-05")
def test_order_is_that_of_the_cosine_with_the_exact_question(file: Path) -> None:
    generator = random.Random(4)  # noqa: S311
    vectors = {f"D{number:03}": noise(generator) for number in range(500)}
    passages = [IndexedPassage(passage(name, "x"), name) for name in vectors]
    build(file, passages, ScriptedEmbedder(vectors.__getitem__))
    index = index_of(file, passages)
    rows = zip(vectors, content(file)["vectors"].tolist(), strict=True)
    stored = {name: (row, math.hypot(*row)) for name, row in rows}

    for _ in range(20):
        query = noise(generator)
        cosine = {
            name: math.sumprod(row, query) / length
            for name, (row, length) in stored.items()
        }

        assert (
            index.search(query)
            == sorted(cosine, key=lambda name: cosine[name], reverse=True)[:30]
        )


@pytest.mark.task("ENB-15")
def test_one_search_is_fast(file: Path) -> None:
    generator = np.random.default_rng(5)
    passages = [
        IndexedPassage(passage(f"D{number}", "x"), str(number))
        for number in range(1816)
    ]
    build(file, passages, ScriptedEmbedder(lambda _: generator.normal(size=1024)))
    index = index_of(file, passages)
    query = tuple(generator.normal(size=1024))
    index.search(query)

    def seconds() -> float:
        start = time.perf_counter()
        index.search(query)
        return time.perf_counter() - start

    # The fastest of many, because the computer can be busy with other work.
    assert min(seconds() for _ in range(100)) < 0.01
