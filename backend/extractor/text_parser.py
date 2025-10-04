import fitz  # PyMuPDF
from loguru import logger
from config.settings import settings


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extracts text content from a text-based (non-scanned) PDF using PyMuPDF.
    Returns the raw extracted text as a string.
    """
    logger.info(f"📝 Extracting text from: {pdf_path}")
    text_content = []

    try:
        with fitz.open(pdf_path) as pdf_document:
            num_pages = pdf_document.page_count
            logger.info(f"📄 Total pages: {num_pages}")

            max_pages = settings.MAX_PAGES or num_pages
            for page_num in range(min(num_pages, max_pages)):
                try:
                    page = pdf_document.load_page(page_num)
                    page_text = page.get_text("text").strip()
                    if not page_text:
                        logger.warning(f"⚠️ Page {page_num+1} is empty or has no extractable text.")
                    text_content.append(page_text)
                except Exception as e:
                    logger.error(f"❌ Failed to read page {page_num+1}: {e}")

    except Exception as e:
        logger.exception(f"❌ Error reading PDF {pdf_path}: {e}")
        return ""

    full_text = "\n".join(text_content)
    logger.success(f"✅ Successfully extracted text from {pdf_path}")
    return full_text
