"""Makes the file of the vectors with the embedding service (C-13)."""

from collections.abc import Sequence
from itertools import batched
from pathlib import Path

import numpy as np

from borrowbay.documents.library import IndexedPassage
from borrowbay.documents.retrieval import Embedder, RetrievalServiceFailure
from borrowbay.documents.vectors import (
    StoredVectors,
    Vectors,
    hash_of,
    normalized,
    read_vectors,
    write_vectors,
)

MAX_TEXTS = 32


async def build_vectors(
    passages: Sequence[IndexedPassage],
    embedder: Embedder,
    file: Path,
    model: str,
    provider: str | None,
) -> int:
    """Ask for the vectors that are absent. The result is their number."""
    stored = read_vectors(file)
    # The file names one provider, so the vectors of another one are made again.
    vectors = stored.usable(model) if stored.provider == (provider or "") else {}
    hashes = tuple(hash_of(item.indexed_text) for item in passages)
    texts = {
        text_hash: item.indexed_text
        for text_hash, item in zip(hashes, passages, strict=True)
        if text_hash not in vectors
    }
    for batch in batched(texts.items(), MAX_TEXTS, strict=False):
        found = await _embed(embedder, [text for _, text in batch])
        vectors |= {
            name: vector for (name, _), vector in zip(batch, found, strict=True)
        }
    if texts or stored.hashes != hashes:
        rows = np.array([vectors[text_hash] for text_hash in hashes], np.float16)
        write_vectors(file, StoredVectors(model, provider or "", hashes, rows))
    return len(texts)


async def _embed(embedder: Embedder, texts: Sequence[str]) -> list[Vectors]:
    vectors = await embedder.embed(texts)
    if len(vectors) != len(texts):
        raise RetrievalServiceFailure("another number of vectors")
    try:
        return [normalized(vector).astype(np.float16) for vector in vectors]
    except ValueError as error:
        raise RetrievalServiceFailure(str(error)) from None
