import argparse
import os
from extractor.text_parser import extract_text_from_pdf
from extractor.ocr_parser import extract_text_from_scanned_pdf
from extractor.cleaner import clean_text
from extractor.file_handler import save_text_file
from extractor.utils import is_scanned_pdf, safe_output_filename
from loguru import logger

# ✅ Configure logger
logger.add("logs/app.log", rotation="1 MB", level="INFO", encoding="utf-8")


def process_pdf(pdf_path: str, output_dir: str, lang: str = "fas", markdown: bool = False):
    """
    Process a single PDF file (scanned or text-based) and extract text.
    """
    logger.info(f"Processing file: {pdf_path}")

    if not os.path.exists(pdf_path):
        logger.error(f"❌ File not found: {pdf_path}")
        return

    try:
        # Detect if scanned or normal PDF
        scanned = is_scanned_pdf(pdf_path)

        if scanned:
            logger.info("Detected scanned PDF. Using OCR...")
            raw_text = extract_text_from_scanned_pdf(pdf_path, lang=lang)
        else:
            logger.info("Detected text-based PDF. Using text extraction...")
            raw_text = extract_text_from_pdf(pdf_path)

        # ✅ Clean and optionally format as Markdown
        cleaned_text = clean_text(raw_text, markdown=markdown)

        # ✅ Generate output path and save
        output_path = safe_output_filename(pdf_path, output_dir)
        save_text_file(cleaned_text, output_path)

        logger.success(f"✅ Successfully processed: {pdf_path}")

    except Exception as e:
        logger.exception(f"❌ Error processing {pdf_path}: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="📄 PDF Text Extractor (Text & OCR) — Convert PDFs to clean .txt for RAG systems"
    )
    parser.add_argument(
        "pdf_paths",
        nargs="+",
        help="Path(s) to the PDF file(s) you want to process"
    )
    parser.add_argument(
        "-o", "--output",
        default="output",
        help="Output directory for extracted .txt files (default: ./output)"
    )
    parser.add_argument(
        "-l", "--lang",
        default="fas",
        help="OCR language code (e.g., 'fas' for Persian, 'eng' for English)"
    )
    parser.add_argument(
        "--markdown",
        action="store_true",
        help="Format output as Markdown (headers, bullets, etc.)"
    )

    args = parser.parse_args()

    # Create output directory if it doesn't exist
    os.makedirs(args.output, exist_ok=True)

    for pdf_path in args.pdf_paths:
        process_pdf(pdf_path, args.output, args.lang, markdown=args.markdown)


if __name__ == "__main__":
    main()
