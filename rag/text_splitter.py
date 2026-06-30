def split_text(text, chunk_size=500, overlap=100):
    """
    Splits text into overlapping chunks.

    Args:
        text (str): Full extracted text.
        chunk_size (int): Number of characters in each chunk.
        overlap (int): Number of overlapping characters.

    Returns:
        list: List of text chunks.
    """

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks  


#Instead of sending one huge paragraph to the AI, we split it into smaller pieces.