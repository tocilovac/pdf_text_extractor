from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import Response, HTMLResponse
from fastapi.staticfiles import StaticFiles
import os

from backend.extractor.text_parser import extract_text_from_pdf
from backend.extractor.ocr_parser import extract_text_from_scanned_pdf
from backend.extractor.cleaner import clean_text
from backend.extractor.utils import is_scanned_pdf

app = FastAPI()

# Serve static files (CSS, JS)
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

# Serve index.html manually
@app.get("/", response_class=HTMLResponse)
def serve_index():
    index_path = os.path.join(frontend_path, "index.html")
    with open(index_path, encoding="utf-8") as f:
        return f.read()

# PDF extraction endpoint
@app.post("/api/extract")
async def extract(file: UploadFile = File(...), format: str = Form("plain")):
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as f:
        f.write(await file.read())

    scanned = is_scanned_pdf(temp_path)
    raw_text = extract_text_from_scanned_pdf(temp_path) if scanned else extract_text_from_pdf(temp_path)

    # Clean the extracted text (no formatting options anymore)
    cleaned = clean_text(raw_text)

    os.remove(temp_path)

    media_type = "text/html" if format == "html" else "text/plain"
    return Response(content=cleaned, media_type=media_type)
