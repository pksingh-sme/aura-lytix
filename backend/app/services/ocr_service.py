import pytesseract
from PIL import Image
import pdf2image
from typing import Dict

def process_file(file_path: str) -> Dict:
    """
    Process a file for OCR.
    """
    if file_path.endswith('.pdf'):
        return _process_pdf(file_path)
    else:
        return _process_image(file_path)

def _process_image(image_path: str) -> Dict:
    """
    Process an image file for OCR.
    """
    image = Image.open(image_path)
    text = pytesseract.image_to_string(image)
    return {"text": text}

def _process_pdf(pdf_path: str) -> Dict:
    """
    Process a PDF file for OCR.
    """
    # Convert PDF to images
    images = pdf2image.convert_from_path(pdf_path)
    
    # Extract text from each page
    text = ""
    for image in images:
        page_text = pytesseract.image_to_string(image)
        text += page_text + "\n\n"
    
    return {"text": text}