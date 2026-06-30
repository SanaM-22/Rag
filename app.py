from flask import Flask, render_template, request, jsonify
from config import Config
import os
import traceback

from rag.pdf_loader import load_pdf
from rag.vector_store import create_vector_store
from rag.chatbot import ask_question

app = Flask(__name__)
app.config.from_object(Config)

# Create required folders
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
os.makedirs(app.config["VECTOR_STORE"], exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_pdf():

    try:

        # Check file
        if "file" not in request.files:
            return jsonify({
                "success": False,
                "message": "No file uploaded."
            }), 400

        file = request.files["file"]

        if file.filename == "":
            return jsonify({
                "success": False,
                "message": "Please select a PDF."
            }), 400

        if not file.filename.lower().endswith(".pdf"):
            return jsonify({
                "success": False,
                "message": "Only PDF files are allowed."
            }), 400

        # Save PDF
        filepath = os.path.join(
            app.config["UPLOAD_FOLDER"],
            file.filename
        )

        file.save(filepath)

        print("\n========== PDF Uploaded ==========")
        print("Saved to:", filepath)

        # Read PDF
        chunks = load_pdf(filepath)

        print("Chunks Created:", len(chunks))

        if len(chunks) == 0:
            raise Exception("No text found inside the PDF.")

        # Create FAISS index
        create_vector_store(chunks)

        print("FAISS Index Created Successfully")
        print("=================================\n")

        return jsonify({
            "success": True,
            "message": "PDF uploaded and indexed successfully."
        })

    except Exception as e:

        print("\n========= ERROR =========")
        traceback.print_exc()
        print("=========================\n")

        return jsonify({
            "success": False,
            "message": str(e)
        }), 500


@app.route("/ask", methods=["POST"])
def ask():

    try:

        data = request.get_json()

        if not data:
            return jsonify({
                "answer": "No request received."
            }), 400

        question = data.get("question", "").strip()

        if question == "":
            return jsonify({
                "answer": "Please enter a question."
            }), 400

        print("Question:", question)

        answer = ask_question(question)

        return jsonify({
            "answer": answer
        })

    except Exception:

        traceback.print_exc()

        return jsonify({
            "answer": "An error occurred while generating the answer."
        }), 500


if __name__ == "__main__":

    print("\n==============================")
    print(" Mini-RAG Server Started")
    print("==============================")
    print("Open http://127.0.0.1:5000")
    print("==============================\n")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )