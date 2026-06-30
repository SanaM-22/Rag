import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    SECRET_KEY = "mini-rag-secret-key"

    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    UPLOAD_FOLDER = "uploads"

    VECTOR_STORE = "vector_store"