from google import genai

from config import Config
from rag.vector_store import search_vector_store

# Create Gemini client
client = genai.Client(api_key=Config.GEMINI_API_KEY)


def ask_question(question):
    """
    Searches the vector store for relevant context
    and asks Gemini to answer based only on that context.
    """

    # Retrieve relevant chunks
    context_chunks = search_vector_store(question)

    context = "\n\n".join(context_chunks)

    prompt = f"""
You are a helpful AI Research Assistant.

Answer ONLY using the context below.

If the answer is not present in the context, reply exactly:

"I couldn't find that information in the uploaded document."

Context:
-------------------------
{context}
-------------------------

Question:
{question}

Answer:
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text