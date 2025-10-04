import os
import fitz  # PyMuPDF
from loguru import logger


def is_pdf_file(file_path: str) -> bool:
    """
    Check if the given file is a valid PDF.
    """
    if not os.path.isfile(file_path):
        logger.error(f"❌ File not found: {file_path}")
        return False

    if not file_path.lower().endswith(".pdf"):
        logger.error(f"❌ Not a PDF file: {file_path}")
        return False

    try:
        with fitz.open(file_path) as _:
            return True
    except Exception as e:
        logger.error(f"❌ Failed to open PDF {file_path}: {e}")
        return False


def is_scanned_pdf(file_path: str) -> bool:
    """
    Heuristic to determine if a PDF is scanned (image-based) or text-based.
    Returns True if it's likely scanned (no extractable text).
    """
    try:
        with fitz.open(file_path) as doc:
            for page in doc:
                text = page.get_text().strip()
                if text:  # Found text on at least one page
                    return False
        return True
    except Exception as e:
        logger.error(f"❌ Error checking PDF type for {file_path}: {e}")
        return False


def safe_output_filename(pdf_path: str, output_dir: str) -> str:
    """
    Generate a clean, safe .txt filename based on the PDF name.
    """
    base_name = os.path.basename(pdf_path)
    name_without_ext = os.path.splitext(base_name)[0]
    safe_name = "".join(c if c.isalnum() or c in ("_", "-") else "_" for c in name_without_ext)
    return os.path.join(output_dir, f"{safe_name}.txt")


def ensure_output_dir(output_dir: str) -> None:
    """
    Create the output directory if it doesn't exist.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        logger.info(f"📁 Created output directory: {output_dir}")


def save_text_to_file(text: str, output_path: str) -> None:
    """
    Save cleaned text to a .txt file using UTF-8 encoding.
    """
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text)
        logger.success(f"💾 Saved extracted text to: {output_path}")
    except Exception as e:
        logger.error(f"❌ Failed to save file {output_path}: {e}")
