import re
import unicodedata
from loguru import logger
import textwrap

def normalize_unicode(text: str) -> str:
    """
    Normalize text to standard Unicode form.
    Useful for Persian and mixed-language text.
    """
    return unicodedata.normalize("NFKC", text)

def remove_extra_spaces(text: str) -> str:
    """
    Clean and normalize whitespace:
    - Collapse multiple spaces/tabs/newlines into single spaces
    - Keep paragraph structure reasonably clean
    """
    text = text.replace("\t", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def fix_ocr_errors(text: str) -> str:
    """
    Basic cleanup for common OCR errors (esp. Persian-English mixed text).
    """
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
    """
    Fix misplaced Persian punctuation and spacing.
    Ensures proper sentence boundaries and spacing.
    """
    text = re.sub(r"\s+([.,،؛؟])", r"\1", text)
    text = re.sub(r"([.,،؛؟])([^\s])", r"\1 \2", text)
    text = re.sub(r"(\.)(\S)", r"\1 \2", text)
    return text

def format_headers(text: str) -> str:
    """
    Detect and format section headers in Persian banking documents.
    Adds RTL-style bullet after the header.
    """
    headers = [
        "خدمات حساب‌ها",
        "حساب‌های جاری",
        "قرض‌الحسنه",
        "سپرده‌های مدت‌دار",
        "حساب‌های ارزی",
        "سرمایه‌گذاری",
        "اطلاعات تماس",
    ]

    for header in headers:
        pattern = rf"(?<!\S)({re.escape(header)})(?!\S)"
        text = re.sub(pattern, r"\n\1 🔹\n", text)

    return text

def format_bullets(text: str) -> str:   
    """
    Detect and format Persian list-like phrases with RTL bullets.
    Applies to phrases like 'شامل ...' or 'شرایط ...' followed by items.
    """
    bullet_candidates = re.findall(r"(شامل|شرایط|ویژگی‌ها).*?((?:\w+،\s*)+\w+)", text)
    for prefix, items in bullet_candidates:
        items_list = items.split("،")
        bullet_text = f"\n{prefix} 🔸:\n" + "\n".join(f"  {item.strip()} -" for item in items_list)
        full_match = f"{prefix} {items}"
        text = text.replace(full_match, bullet_text)
    return text

def format_markdown(text: str) -> str:
    """
    Convert formatted text to Markdown-style output.
    Headers → ##, Bullets → -, Paragraphs preserved.
    """
    text = re.sub(r"\n(.+?) 🔹\n", r"\n## \1\n", text)
    text = re.sub(r"^  (.+?) -", r"- \1", text, flags=re.MULTILINE)
    text = re.sub(r"^(.+?) 🔸:", r"**\1:**", text, flags=re.MULTILINE)
    return text

def clean_text(text: str, markdown: bool = False) -> str:
    """
    Clean and wrap extracted text for better readability.
    Preserves paragraph structure and wraps each paragraph individually.
    Optional Markdown formatting.
    """
    logger.info("🧼 Starting text cleaning...")

    text = normalize_unicode(text)
    text = fix_ocr_errors(text)
    text = fix_punctuation(text)

    # ✅ Split only by double newlines to preserve sentence flow
    paragraphs = re.split(r"\n{2,}", text)
    cleaned_paragraphs = []

    for p in paragraphs:
        p = remove_extra_spaces(p)
        wrapped = textwrap.fill(p.strip(), width=120)
        cleaned_paragraphs.append(wrapped)

    final_text = "\n\n".join(cleaned_paragraphs)

    # ✅ Apply formatting after wrapping
    final_text = format_headers(final_text)
    final_text = format_bullets(final_text)

    if markdown:
        final_text = format_markdown(final_text)

    logger.success("✨ Text cleaning completed.")
    return final_text
