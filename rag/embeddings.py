from sentence_transformers import SentenceTransformer

# Load the embedding model only once
model = SentenceTransformer("all-MiniLM-L6-v2")


def create_embeddings(chunks):
    """
    Converts a list of text chunks into vector embeddings.

    Args:
        chunks (list): List of text chunks.

    Returns:
        embeddings: Vector embeddings.
    """
    embeddings = model.encode(chunks)
    return embeddings   


#After chunking
#the SentenceTransformer model converts each chunk into a numerical vector (embedding)
#These vectors are what FAISS uses to find the most relevant text when the user asks a question.
