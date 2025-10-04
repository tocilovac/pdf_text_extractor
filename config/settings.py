import os

# 📝 Default language for OCR
# You can use multiple languages like: "fas+eng" (Persian + English)
OCR_LANGUAGE = "fas+eng"

# 🧭 Default output directory for extracted .txt files
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# ⚙️ OCR Settings (Tesseract)
TESSERACT_CONFIG = r"--oem 3 --psm 6"

# 🧼 Cleaner Settings
# True = remove empty lines, multiple spaces, etc.
CLEAN_TEXT = True

# 🧪 Debug mode for verbose logging
DEBUG_MODE = True

# 📄 File encoding for output text files
OUTPUT_ENCODING = "utf-8"

# 🚀 Performance settings
# For example, max pages to process to avoid long runtimes on very large PDFs
MAX_PAGES = None  # or set to an int like 200

# ✅ Supported file extensions (in case we add more formats later)
SUPPORTED_EXTENSIONS = [".pdf"]
