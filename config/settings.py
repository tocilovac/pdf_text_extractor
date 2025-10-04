import os
from pydantic_settings import BaseSettings  # ✅ Updated for Pydantic v2

class Settings(BaseSettings):
    # 📝 OCR language support (Persian + English)
    # OCR_LANGUAGE: str = "fas+eng"
    OCR_LANGUAGE: str = "fas"

    # ⚙️ Tesseract configuration
    TESSERACT_CONFIG: str = "--oem 3 --psm 6"
    OCR_DPI: int = 300

    # 🧭 Output directory
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    OUTPUT_DIR: str = os.path.join(BASE_DIR, "output")

    # 📄 File encoding
    OUTPUT_ENCODING: str = "utf-8"

    # 🧼 Cleaner settings
    CLEAN_TEXT: bool = True

    # 🧪 Debug mode
    DEBUG_MODE: bool = True

    # 🚀 Performance settings
    MAX_PAGES: int | None = None  # Set to int like 200 if needed

    # ✅ Supported file extensions
    SUPPORTED_EXTENSIONS: list[str] = [".pdf"]

settings = Settings()
