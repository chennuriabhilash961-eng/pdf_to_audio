import os
import re

def ensure_directory(directory_path: str = "output_audio"):
    if not os.path.exists(directory_path):
        os.makedirs(directory_path)

def split_text_smart(text: str, max_chars: int = 1000) -> list:
    if not text.strip():
        return []

    sentences = re.split(r"(?<=[.!?])\s+", text)
    chunks, current = [], ""

    for sentence in sentences:
        if len(current) + len(sentence) <= max_chars:
            current += " " + sentence if current else sentence
        else:
            chunks.append(current.strip())
            current = sentence

    if current:
        chunks.append(current.strip())

    return chunks

def validate_pdf_path(file_path: str):
    if not os.path.exists(file_path):
        raise FileNotFoundError("PDF file does not exist.")
    if not file_path.lower().endswith(".pdf"):
        raise ValueError("Only PDF files are allowed.")


if __name__ == "__main__":
    print(split_text_smart("Hello. This is a test. Another sentence here.", 20))
