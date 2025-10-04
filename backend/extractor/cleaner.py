import re
import unicodedata
import textwrap
from loguru import logger

def normalize_unicode(text: str) -> str:
    return unicodedata.normalize("NFKC", text)

def remove_extra_spaces(text: str) -> str:
    text = text.replace("\t", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def fix_ocr_errors(text: str) -> str:
    replacements = {
        "ي": "ی",
        "ك": "ک",
        "ـ": "",
        "…": "...",
    }
    for wrong, right in replacements.items():
        text = text.replace(wrong, right)
    text = re.sub(r"[\x00-\x1f\x7f]", "", text)
    return text

def fix_punctuation(text: str) -> str:
    text = re.sub(r"\s+([.,،؛؟])", r"\1", text)
    text = re.sub(r"([.,،؛؟])([^\s])", r"\1 \2", text)
    text = re.sub(r"(\.)(\S)", r"\1 \2", text)
    return text

def fix_phrase_order(text: str) -> str:
    reversals = {
        "شرکتی حساب‌های": "حساب‌های شرکتی",
        "مدت‌دار سپرده‌های": "سپرده‌های مدت‌دار",
        "ارزی حساب‌های": "حساب‌های ارزی",
        "تماس اطلاعات": "اطلاعات تماس",
        "سرمایه‌گذاری خدمات": "خدمات سرمایه‌گذاری",
        "نوین بانک": "بانک نوین",
        "اقتصاد نوین بانک": "بانک اقتصاد نوین",
    }
    for wrong, right in reversals.items():
        if wrong in text:
            logger.info(f"🔁 Fixed phrase: {wrong} → {right}")
            text = text.replace(wrong, right)
    return text

def fix_misplaced_periods(text: str) -> str:
    # Remove periods before common verb suffixes
    verb_suffixes = [
        "می‌شود", "می‌گردد", "می‌باشد", "می‌کنند", "می‌سازد", "می‌نماید",
        "می‌گیرد", "می‌پذیرد", "می‌خواهد", "می‌دارد", "می‌رسد", "می‌پردازد"
    ]
    for suffix in verb_suffixes:
        pattern = rf"(\w+)\s*\.\s*{suffix}"
        replacement = r"\1 " + suffix
        text = re.sub(pattern, replacement, text)

    # Remove periods after short connector words
    text = re.sub(r"\b(برای|به|در|از|با|که|تا|و|یا)\s*\.\s+", r"\1 ", text)

    # Remove stray periods not at sentence boundaries
    text = re.sub(r"\.(?=\s+\w)", "", text)

    # Remove double periods
    text = re.sub(r"\.\s*\.", ".", text)

    return text

def clean_text(text: str) -> str:
    logger.info("🧼 Cleaning OCR text...")

    text = normalize_unicode(text)
    text = fix_ocr_errors(text)
    # text = fix_phrase_order(text)
    text = fix_misplaced_periods(text)
    text = fix_punctuation(text)

    lines = [line.strip() for line in text.splitlines() if line.strip()]
    paragraphs = []
    buffer = ""
    for line in lines:
        buffer += " " + line
        if re.search(r"[.!؟]$", line):
            paragraphs.append(buffer.strip())
            buffer = ""
    if buffer:
        paragraphs.append(buffer.strip())

    cleaned_paragraphs = []
    for p in paragraphs:
        p = remove_extra_spaces(p)
        wrapped = textwrap.fill(p.strip(), width=120)
        cleaned_paragraphs.append(wrapped)

    final_text = "\n\n".join(cleaned_paragraphs)
    logger.success("✅ Text cleaning finished.")
    return final_text
