import os
import pytesseract
from pdf2image import convert_from_path
from loguru import logger
from config.settings import settings
from backend.extractor.cleaner import clean_text  # ✅ Added cleaner

def extract_text_from_scanned_pdf(pdf_path: str) -> str:
    """
    Extracts and cleans text from scanned PDFs using OCR.
    """
    logger.info(f"🔍 Starting OCR extraction for: {pdf_path}")
    text_content = []

    try:
        images = convert_from_path(pdf_path, dpi=settings.OCR_DPI)
        total_pages = len(images)
        max_pages = settings.MAX_PAGES or total_pages

        for i, image in enumerate(images[:max_pages]):
            logger.info(f"🤖 OCR on page {i+1}/{total_pages}...")
            page_text = pytesseract.image_to_string(
                image,
                lang=settings.OCR_LANGUAGE,
                config=settings.TESSERACT_CONFIG
            )
            if page_text.strip():
                text_content.append(page_text)
            else:
                logger.warning(f"⚠️ Page {i+1} appears blank or unreadable.")

    except Exception as e:
        logger.exception(f"❌ OCR failed for {pdf_path}: {e}")
        return ""

    raw_text = "\n".join(text_content)
    cleaned_text = clean_text(raw_text)
    logger.success(f"✅ OCR and cleaning completed for {pdf_path}")
    return cleaned_text
