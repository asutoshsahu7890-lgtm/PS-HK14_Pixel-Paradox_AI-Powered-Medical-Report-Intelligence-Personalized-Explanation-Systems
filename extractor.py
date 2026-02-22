import PyPDF2
import pytesseract
from PIL import Image
import os
import tempfile
from pdf2image import convert_from_path

# Set Tesseract path (IMPORTANT for Windows)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(file_path):
    text = ""
    file_ext = os.path.splitext(file_path)[1].lower()
    
    # Support for .txt files - direct text reading
    if file_ext == '.txt':
        print("📄 Processing text file...")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            print(f"✅ Extracted {len(text)} characters from text file")
            return text
        except Exception as e:
            print("Text file reading error:", e)
            return ""
    
    # Support for image files
    elif file_ext in ['.jpg', '.jpeg', '.png', '.bmp']:
        print("🖼️ Processing image file...")
        try:
            image = Image.open(file_path)
            text = pytesseract.image_to_string(image)
            print(f"✅ Extracted {len(text)} characters from image")
            return text
        except Exception as e:
            print("Image OCR error:", e)
            return ""

    # PDF processing
    elif file_ext == '.pdf':
        # Try normal text extraction first
        try:
            with open(file_path, "rb") as file:
                reader = PyPDF2.PdfReader(file)
                for page in reader.pages:
                    text += page.extract_text() or ""
        except Exception as e:
            print("PDF text extraction error:", e)

        # If no text found → use OCR
        if not text.strip():
            print("⚠ No text found, running OCR...")

            try:
                images = convert_from_path(file_path)

                for image in images:
                    text += pytesseract.image_to_string(image)

            except Exception as e:
                print("OCR error:", e)

    return text
