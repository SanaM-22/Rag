import faiss
import numpy as np
import pickle
import os

from rag.embeddings import create_embeddings

# File locations
INDEX_PATH = "vector_store/faiss.index"
CHUNKS_PATH = "vector_store/chunks.pkl"


def create_vector_store(chunks):
    """
    Creates a FAISS vector database from text chunks.
    """

    embeddings = create_embeddings(chunks)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    os.makedirs("vector_store", exist_ok=True)

    faiss.write_index(index, INDEX_PATH)

    with open(CHUNKS_PATH, "wb") as f:
        pickle.dump(chunks, f)


def search_vector_store(query, top_k=3):
    """
    Searches the FAISS index and returns the most relevant chunks.
    """

    index = faiss.read_index(INDEX_PATH)

    with open(CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)

    query_embedding = create_embeddings([query])

    query_embedding = np.array(query_embedding).astype("float32")

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for idx in indices[0]:
        if idx < len(chunks):
            results.append(chunks[idx])

    return results   