from PyPDF2 import PdfReader

from rag.text_splitter import split_text


def load_pdf(pdf_path):
    """
    Reads a PDF file, extracts text,
    splits it into chunks,
    and returns the chunks.
    """

    reader = PdfReader(pdf_path)

    full_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            full_text += text + "\n"

    chunks = split_text(full_text)

    return chunks   


#When a user uploads a PDF:
#Opens the PDF.
#Reads every page.
#Extracts all the text.
#Combines the text.
#Passes the text to the chunking function.
#Returns a list of text chunks.