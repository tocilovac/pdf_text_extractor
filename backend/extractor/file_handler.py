import os
from typing import List
from config import settings
from datetime import datetime

def list_pdf_files(input_dir: str) -> List[str]:
    """
    List all supported PDF files in the given directory.
    """
    pdf_files = []
    for file in os.listdir(input_dir):
        if file.lower().endswith(tuple(settings.SUPPORTED_EXTENSIONS)):
            pdf_files.append(os.path.join(input_dir, file))
    return pdf_files

def generate_output_filename(pdf_path: str) -> str:
    """
    Generate a clean output .txt filename based on PDF name and timestamp.
    """
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_name = f"{base_name}_{timestamp}.txt"
    return os.path.join(settings.OUTPUT_DIR, output_name)

def save_text_file(text: str, output_path: str):
    """
    Save extracted text to a .txt file with proper encoding.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding=settings.OUTPUT_ENCODING) as f:
        f.write(text)

    if settings.DEBUG_MODE:
        print(f"[✅] Saved extracted text to: {output_path}")

def file_exists(path: str) -> bool:
    """Check if a file exists."""
    return os.path.isfile(path)
