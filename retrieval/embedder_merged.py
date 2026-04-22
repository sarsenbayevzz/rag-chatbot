import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


PROCESSED_DIR = Path("data/processed")
DOCUMENTS_FILE = PROCESSED_DIR / "documents_merged.json"
EMBEDDINGS_FILE = PROCESSED_DIR / "embeddings_merged.npy"
METADATA_FILE = PROCESSED_DIR / "metadata_merged.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_documents():
    with open(DOCUMENTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_metadata(documents):
    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(documents, f, ensure_ascii=False, indent=2)


def build_embeddings():
    documents = load_documents()
    texts = [doc["text"] for doc in documents]

    model = SentenceTransformer(MODEL_NAME)

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    np.save(EMBEDDINGS_FILE, embeddings)
    save_metadata(documents)

    print(f"Embeddings shape: {embeddings.shape}")
    print(f"Saved embeddings to: {EMBEDDINGS_FILE}")
    print(f"Saved metadata to: {METADATA_FILE}")


if __name__ == "__main__":
    build_embeddings()