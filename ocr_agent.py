import pytesseract
from PIL import Image
import pdfplumber
import os

def extract_text_from_image(image_path):
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return text
def extract_text_from_pdf(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

    return text
def ocr_agent(file_path):
    file_path = file_path.lower()

    if file_path.endswith((".png", ".jpg", ".jpeg")):
        return extract_text_from_image(file_path)

    elif file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    else:
        raise ValueError("Unsupported file format")
