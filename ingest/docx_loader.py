import re
from docx import Document
from pathlib import Path


def load_docx_paragraphs(file_path: str):
    doc = Document(file_path)
    paragraphs = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    return paragraphs


def detect_doc_type(filename: str) -> str:
    name = filename.lower()
    if "glossary" in name:
        return "concept"
    if "thinkers" in name:
        return "person"
    return "docx"


def parse_glossary(paragraphs, file_path: Path):
    results = []

    for i, para in enumerate(paragraphs):
        if " is " in para or " was " in para:
            title = para.split(" is ")[0].split(" was ")[0].strip()
        else:
            title = f"Entry {i+1}"

        results.append({
            "text": para,
            "source": file_path.name,
            "type": "concept",
            "chunk_id": f"{file_path.stem}_{i}",
            "metadata": {
                "title": title
            }
        })

    return results


def split_thinkers_text(paragraphs):
    full_text = "\n".join(paragraphs)

    pattern = r'(?=(?:[A-Z][a-z]+(?:\s+[A-Z][a-z\-\.\']+){0,3}\s*\([^)]+\)\s*(?:is|was)))'
    parts = re.split(pattern, full_text)
    parts = [p.strip() for p in parts if p.strip()]

    clean_parts = []
    for part in parts:
        if len(part.split()) > 8:
            clean_parts.append(part)

    return clean_parts


def extract_thinker_name(text: str):
    match = re.match(r'^([A-Z][a-z]+(?:\s+[A-Z][a-z\-\.\']+){0,3})\s*\([^)]+\)', text)
    if match:
        return match.group(1).strip()
    return "Unknown Thinker"


def parse_thinkers(paragraphs, file_path: Path):
    thinker_blocks = split_thinkers_text(paragraphs)
    results = []

    for i, block in enumerate(thinker_blocks):
        title = extract_thinker_name(block)

        results.append({
            "text": block,
            "source": file_path.name,
            "type": "person",
            "chunk_id": f"{file_path.stem}_{i}",
            "metadata": {
                "title": title
            }
        })

    return results


def parse_docx_file(file_path: str):
    file_path = Path(file_path)
    paragraphs = load_docx_paragraphs(str(file_path))
    doc_type = detect_doc_type(file_path.name)

    if doc_type == "concept":
        return parse_glossary(paragraphs, file_path)

    if doc_type == "person":
        return parse_thinkers(paragraphs, file_path)

    full_text = "\n".join(paragraphs)
    return [{
        "text": full_text,
        "source": file_path.name,
        "type": "docx",
        "chunk_id": f"{file_path.stem}_0",
        "metadata": {
            "title": file_path.stem
        }
    }]