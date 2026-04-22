import json
from pathlib import Path

from ingest.docx_loader import parse_docx_file
from ingest.ppt_loader_merged import parse_pptx_file_merged


RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
OUTPUT_FILE = PROCESSED_DIR / "documents_merged.json"


def collect_files():
    files = []
    for path in RAW_DIR.iterdir():
        if path.is_file():
            files.append(path)
    return files


def parse_file(file_path: Path):
    suffix = file_path.suffix.lower()

    if suffix == ".docx":
        return parse_docx_file(str(file_path))

    if suffix == ".pptx":
        return parse_pptx_file_merged(str(file_path), group_size=2)

    return []


def run_ingestion():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    all_chunks = []
    files = collect_files()

    for file_path in files:
        parsed_chunks = parse_file(file_path)
        all_chunks.extend(parsed_chunks)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(all_chunks, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(all_chunks)} chunks to {OUTPUT_FILE}")


if __name__ == "__main__":
    run_ingestion()