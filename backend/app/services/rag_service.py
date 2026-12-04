
import json
import logging
import os
import tempfile

from pathlib import Path
from threading import RLock

import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

from backend.app.database.rag_memory import (
    candidate_indexes,
    candidate_chunks,
)

from backend.app.services.privacy_service import (
    redact_sensitive_information,
)


logger = logging.getLogger(__name__)

MODEL_NAME = "all-MiniLM-L6-v2"

CHUNK_SIZE = 500

MAX_RESUME_CHARS = 500_000

MAX_CHUNKS = 2000

MAX_JSON_BYTES = 8 * 1024 * 1024

MAX_INDEX_BYTES = 32 * 1024 * 1024

VECTOR_DIR = Path("uploads/vector_store")

storage_lock = RLock()

model = None


# --------------------------------------------------
# Embedding Model
# --------------------------------------------------

def get_embedding_model():

    global model

    with storage_lock:

        if model is None:

            model = SentenceTransformer(MODEL_NAME)

        return model


# --------------------------------------------------
# Candidate ID Validation
# --------------------------------------------------

def validate_candidate_id(candidate_id):

    if type(candidate_id) is not int or candidate_id <= 0:

        raise ValueError("Invalid candidate ID.")


# --------------------------------------------------
# Chunk Validation
# --------------------------------------------------

def validate_chunks(chunks):

    if not isinstance(chunks, list):

        raise ValueError("Invalid chunk storage format.")

    if not chunks or len(chunks) > MAX_CHUNKS:

        raise ValueError("Invalid number of resume chunks.")

    if not all(
        isinstance(chunk, str)
        and 0 < len(chunk) <= CHUNK_SIZE
        for chunk in chunks
    ):

        raise ValueError("Invalid resume chunk content.")

    return chunks


# --------------------------------------------------
# Storage Paths
# --------------------------------------------------

def get_storage_paths(candidate_id):

    validate_candidate_id(candidate_id)

    return (
        VECTOR_DIR / f"{candidate_id}.index",
        VECTOR_DIR / f"{candidate_id}.json",
    )


# --------------------------------------------------
# Load JSON Chunks
# --------------------------------------------------

def load_json_chunks(candidate_id):

    _, chunk_path = get_storage_paths(candidate_id)

    if not chunk_path.is_file():

        return []

    if chunk_path.stat().st_size > MAX_JSON_BYTES:

        raise ValueError("Chunk storage exceeds size limit.")

    with chunk_path.open("r", encoding="utf-8") as file:

        chunks = json.load(file)

    return validate_chunks(chunks)


# --------------------------------------------------
# Build FAISS Index
# --------------------------------------------------

def build_faiss_index(candidate_id, text):

    validate_candidate_id(candidate_id)

    if not isinstance(text, str) or not text.strip():

        raise ValueError("Resume text is empty.")

    if len(text) > MAX_RESUME_CHARS:

        raise ValueError("Resume text exceeds size limit.")

    # Redact before splitting to prevent sensitive
    # information from crossing chunk boundaries.

    safe_text = redact_sensitive_information(text)

    chunks = [
        safe_text[i:i + CHUNK_SIZE]
        for i in range(0, len(safe_text), CHUNK_SIZE)
    ]

    validate_chunks(chunks)

    embedding_model = get_embedding_model()

    embeddings = np.asarray(
        embedding_model.encode(chunks),
        dtype=np.float32,
    )

    if (
        embeddings.ndim != 2
        or embeddings.shape[0] != len(chunks)
        or not np.isfinite(embeddings).all()
    ):

        raise ValueError("Invalid resume embeddings.")

    index = faiss.IndexFlatL2(embeddings.shape[1])

    index.add(embeddings)

    if index.ntotal != len(chunks):

        raise ValueError("Index and chunk count mismatch.")

    VECTOR_DIR.mkdir(parents=True, exist_ok=True)

    index_path, chunk_path = get_storage_paths(
        candidate_id
    )

    with storage_lock:

        with tempfile.TemporaryDirectory(
            dir=VECTOR_DIR
        ) as temp_dir:

            temp_dir = Path(temp_dir)

            temp_index = temp_dir / "resume.index"

            temp_json = temp_dir / "resume.json"

            faiss.write_index(
                index,
                str(temp_index),
            )

            with temp_json.open(
                "w",
                encoding="utf-8",
            ) as file:

                json.dump(
                    chunks,
                    file,
                    ensure_ascii=False,
                    indent=2,
                )

            if temp_index.stat().st_size > MAX_INDEX_BYTES:

                raise ValueError("Index exceeds size limit.")

            if temp_json.stat().st_size > MAX_JSON_BYTES:

                raise ValueError("JSON exceeds size limit.")

            candidate_indexes.pop(candidate_id, None)
            candidate_chunks.pop(candidate_id, None)

            os.replace(temp_index, index_path)

            os.replace(temp_json, chunk_path)

        candidate_indexes[candidate_id] = index

        candidate_chunks[candidate_id] = chunks

    logger.info(
        "FAISS and JSON storage created for candidate ID=%s",
        candidate_id,
    )

    return index


# --------------------------------------------------
# Load Candidate Vector Data
# --------------------------------------------------

def load_candidate_data(candidate_id):

    validate_candidate_id(candidate_id)

    with storage_lock:

        if (
            candidate_id in candidate_indexes
            and candidate_id in candidate_chunks
        ):

            index = candidate_indexes[candidate_id]

            chunks = validate_chunks(
                candidate_chunks[candidate_id]
            )

            if index.ntotal != len(chunks):

                raise ValueError(
                    "Cached index and chunk count mismatch."
                )

            return index, chunks

        index_path, chunk_path = get_storage_paths(
            candidate_id
        )

        if not index_path.is_file():

            return None, []

        if not chunk_path.is_file():

            return None, []

        chunks = load_json_chunks(candidate_id)

        if index_path.stat().st_size > MAX_INDEX_BYTES:

            raise ValueError("FAISS index exceeds size limit.")

        # Only load indexes from trusted local storage.

        index = faiss.read_index(str(index_path))

        expected_dimension = (
            get_embedding_model()
            .get_sentence_embedding_dimension()
        )

        if index.d != expected_dimension:

            raise ValueError("Embedding dimension mismatch.")

        if index.ntotal != len(chunks):

            raise ValueError("Index and chunk count mismatch.")

        candidate_indexes[candidate_id] = index

        candidate_chunks[candidate_id] = chunks

        return index, chunks


# --------------------------------------------------
# Retrieve Relevant Resume Chunks
# --------------------------------------------------

def retrieve_chunks(candidate_id, question, top_k=3):

    try:

        validate_candidate_id(candidate_id)

        if not isinstance(question, str):

            return []

        if not question.strip():

            return []

        if type(top_k) is not int or top_k <= 0:

            return []

        index, chunks = load_candidate_data(
            candidate_id
        )

        if index is None or not chunks:

            return []

        safe_question = redact_sensitive_information(
            question
        )

        embedding_model = get_embedding_model()

        query_embedding = np.asarray(
            embedding_model.encode([safe_question]),
            dtype=np.float32,
        )

        if (
            query_embedding.shape != (1, index.d)
            or not np.isfinite(query_embedding).all()
        ):

            return []

        k = min(top_k, index.ntotal)

        distances, indices = index.search(
            query_embedding,
            k,
        )

        results = [
            chunks[int(idx)]
            for idx in indices[0]
            if 0 <= idx < len(chunks)
        ]

        return results

    except Exception:

        logger.exception(
            "Resume retrieval failed for candidate ID=%s",
            candidate_id,
        )

        return []


# --------------------------------------------------
# Full Resume Context
# --------------------------------------------------

def get_full_resume_context(
    candidate_id,
    max_chars=20000,
):

    validate_candidate_id(candidate_id)

    if type(max_chars) is not int or max_chars <= 0:

        raise ValueError("Invalid context length.")

    with storage_lock:

        if candidate_id in candidate_chunks:

            chunks = validate_chunks(
                candidate_chunks[candidate_id]
            )

        else:

            chunks = load_json_chunks(candidate_id)

        if not chunks:

            return ""

        full_context = "".join(chunks)

    full_context = redact_sensitive_information(
        full_context
    )

    if len(full_context) > max_chars:

        full_context = (
            full_context[:max_chars]
            + "\n\n[Resume context truncated due to length limit.]"
        )

    return full_context
