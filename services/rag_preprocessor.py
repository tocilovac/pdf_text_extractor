import re
from typing import List, Dict

# Optional: You can externalize these settings into config/settings.py
CHUNK_SIZE = 500           # Number of characters per chunk (can tweak)
CHUNK_OVERLAP = 50         # Overlap between chunks to preserve context
MIN_CHUNK_LENGTH = 100     # Avoid tiny meaningless chunks


def clean_text(text: str) -> str:
    """
    Clean and normalize text for chunking:
    - Remove extra whitespace
    - Normalize line breaks
    - Remove strange characters
    """
    text = text.replace('\r', ' ')
    text = text.replace('\n', ' ')
    text = re.sub(r'\s+', ' ', text)   # Collapse multiple spaces
    text = text.strip()
    return text


def split_into_chunks(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    """
    Split the text into overlapping chunks for better context retention in RAG.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if len(chunk) < MIN_CHUNK_LENGTH:
            break

        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks


def generate_metadata(chunks: List[str], source_file: str) -> List[Dict]:
    """
    Create metadata for each chunk for indexing in a vector DB.
    """
    metadata = []
    for idx, chunk in enumerate(chunks):
        metadata.append({
            "chunk_id": idx,
            "source_file": source_file,
            "text_length": len(chunk)
        })
    return metadata


def preprocess_for_rag(text: str, source_file: str) -> List[Dict]:
    """
    Full pipeline: clean text → split into chunks → attach metadata.
    Returns a list of chunk dictionaries: { "content": ..., "metadata": ... }
    """
    cleaned = clean_text(text)
    chunks = split_into_chunks(cleaned)
    metadata_list = generate_metadata(chunks, source_file)

    processed = []
    for chunk, meta in zip(chunks, metadata_list):
        processed.append({
            "content": chunk,
            "metadata": meta
        })

    return processed
