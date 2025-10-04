# 📝 PDF Text Extractor & RAG Preprocessor

A powerful Python tool for extracting clean text from both **text-based** and **scanned (OCR)** PDF files.  
It also preprocesses the text into **RAG-friendly chunks** with metadata for use in AI applications such as Retrieval-Augmented Generation (RAG) systems.

---

## 🚀 Features

- ✅ Extracts text from **text-based PDFs** using `pdfminer.six`  
- 🧠 Uses **Tesseract OCR** for scanned PDFs (supports Persian 🇮🇷 & English 🇬🇧)  
- 🧼 Cleans and normalizes extracted text for downstream AI processing  
- 🧩 Splits text into structured chunks with overlap for better retrieval context  
- 📝 Adds metadata to each chunk (filename, chunk index, length, etc.)  
- 📂 Saves clean `.txt` files automatically to the `output/` folder  
- ⚡ Easy to integrate with RAG pipelines or vector databases

---

## 📁 Project Structure

pdf_text_extractor/
├── main.py # CLI entry point
├── extractor/
│ ├── init.py
│ ├── text_parser.py # Handles text-based PDFs
│ ├── ocr_parser.py # Handles scanned PDFs with OCR
│ ├── cleaner.py # Cleans extracted text
│ ├── file_handler.py # (Optional) File reading/writing helpers
│ └── utils.py # Helper functions
├── services/
│ ├── init.py
│ └── rag_preprocess.py # Prepares text chunks for RAG
├── output/ # Stores extracted .txt files
├── samples/ # Test PDFs (Persian + English)
├── config/
│ └── settings.py # OCR language & configuration
├── requirements.txt # Dependencies
└── README.md # You're here 😎