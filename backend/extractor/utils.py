import os
import fitz  # PyMuPDF
from loguru import logger
from config.settings import settings  


def is_pdf_file(file_path: str) -> bool:
    """
    Check if the given file is a valid PDF.
    """
    if not os.path.isfile(file_path):
        logger.error(f"❌ File not found: {file_path}")
        return False

    if not file_path.lower().endswith(tuple(settings.SUPPORTED_EXTENSIONS)):
        logger.error(f"❌ Unsupported file type: {file_path}")
        return False

    try:
        with fitz.open(file_path) as _:
            return True
    except Exception as e:
        logger.error(f"❌ Failed to open PDF {file_path}: {e}")
        return False

def is_scanned_pdf(file_path: str, threshold: float = 0.9) -> bool:
    """
    Heuristic to determine if a PDF is scanned (image-based) or text-based.
    Returns True if most pages have no extractable text.
    """
    try:
        with fitz.open(file_path) as doc:
            total_pages = len(doc)
            empty_pages = sum(1 for page in doc if not page.get_text().strip())

            ratio = empty_pages / total_pages
            logger.info(f"📊 Scanned page ratio: {empty_pages}/{total_pages} ({ratio:.2f})")

            return ratio >= threshold
    except Exception as e:
        logger.error(f"❌ Error checking PDF type for {file_path}: {e}")
        return False

def safe_output_filename(pdf_path: str, output_dir: str = settings.OUTPUT_DIR) -> str:
    """
    Generate a clean, safe .txt filename based on the PDF name.
    """
    base_name = os.path.basename(pdf_path)
    name_without_ext = os.path.splitext(base_name)[0]
    safe_name = "".join(c if c.isalnum() or c in ("_", "-") else "_" for c in name_without_ext)
    return os.path.join(output_dir, f"{safe_name}.txt")

def ensure_output_dir(output_dir: str = settings.OUTPUT_DIR) -> None:
    """
    Create the output directory if it doesn't exist.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        logger.info(f"📁 Created output directory: {output_dir}")

def save_text_to_file(text: str, output_path: str) -> None:
    """
    Save cleaned text to a .txt file using configured encoding.
    """
    try:
        with open(output_path, "w", encoding=settings.OUTPUT_ENCODING) as f:
            f.write(text)
        logger.success(f"💾 Saved extracted text to: {output_path}")
    except Exception as e:
        logger.error(f"❌ Failed to save file {output_path}: {e}")
