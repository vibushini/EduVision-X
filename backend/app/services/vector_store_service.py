import faiss
import numpy as np


def create_faiss_index(
    embeddings
):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    embeddings = np.array(
        embeddings
    ).astype(
        "float32"
    )

    index.add(
        embeddings
    )

    return index
def search_index(
    index,
    query_embedding,
    k=3
):

    distances, indices = index.search(
        query_embedding,
        k
    )

    return distances, indices