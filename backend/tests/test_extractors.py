import os
import pytest
from extractor import text_parser, ocr_parser, cleaner, utils

# ✅ Paths
SAMPLES_DIR = os.path.join(os.path.dirname(__file__), "..", "samples")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")

# ---------- 📄 TEXT & OCR PARSER TESTS ----------
def test_extract_text_from_all_pdfs():
    pdf_files = [f for f in os.listdir(SAMPLES_DIR) if f.endswith(".pdf")]
    assert pdf_files, "No PDF files found in samples/"

    for filename in pdf_files:
        file_path = os.path.join(SAMPLES_DIR, filename)
        is_scanned = utils.is_scanned_pdf(file_path)

        if is_scanned:
            text = ocr_parser.extract_text_from_scanned_pdf(file_path)
            assert isinstance(text, str)
            assert len(text.strip()) > 0, f"OCR failed for {filename}"
        else:
            text = text_parser.extract_text_from_pdf(file_path)
            assert isinstance(text, str)
            assert len(text.strip()) > 0, f"Text extraction failed for {filename}"

# ---------- 🧼 CLEANER TEST ----------
def test_cleaner_basic_text_cleaning():
    raw_text = "   Hello \n\n   World! \t\t OCR  "
    cleaned = cleaner.clean_text(raw_text)
    assert cleaned == "Hello World! OCR"

# ---------- 📁 OUTPUT FOLDER TEST ----------
def test_output_folder_exists():
    assert os.path.exists(OUTPUT_DIR), "Output folder should exist"
