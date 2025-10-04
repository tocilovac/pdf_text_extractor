import pytesseract
from pdf2image import convert_from_path
from loguru import logger
import os
from typing import Optional

# Optional: specify Tesseract path manually if not added to system PATH (esp. Windows)
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_scanned_pdf(pdf_path: str, lang: str = "eng+fas", dpi: int = 300) -> str:
    """
    Extracts text from scanned PDFs using OCR.
    - lang: OCR languages (e.g. "eng" for English, "fas" for Persian, or "eng+fas" for both)
    - dpi: resolution for image conversion, higher DPI = better OCR accuracy
    """
    logger.info(f"🔍 Starting OCR extraction for: {pdf_path}")
    text_content = []

    try:
        # Convert PDF to list of images (one per page)
        logger.info(f"🖼 Converting PDF pages to images...")
        images = convert_from_path(pdf_path, dpi=dpi)

        logger.info(f"📄 Total pages to OCR: {len(images)}")
        for i, image in enumerate(images):
            logger.info(f"🤖 Performing OCR on page {i+1}/{len(images)}...")
            page_text = pytesseract.image_to_string(image, lang=lang)
            text_content.append(page_text)

    except Exception as e:
        logger.exception(f"❌ OCR failed for {pdf_path}: {e}")
        return ""

    full_text = "\n".join(text_content)
    logger.success(f"✅ OCR extraction completed for {pdf_path}")
    return full_text
