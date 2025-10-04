import fitz  # PyMuPDF
from loguru import logger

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

            for page_num in range(num_pages):
                page = pdf_document.load_page(page_num)
                page_text = page.get_text("text")  # Extract textual content
                text_content.append(page_text)

    except Exception as e:
        logger.exception(f"❌ Error reading PDF {pdf_path}: {e}")
        return ""

    full_text = "\n".join(text_content)
    logger.success(f"✅ Successfully extracted text from {pdf_path}")
    return full_text
