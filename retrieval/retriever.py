import json
from pathlib import Path

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


PROCESSED_DIR = Path("data/processed")
INDEX_FILE = PROCESSED_DIR / "faiss.index"
METADATA_FILE = PROCESSED_DIR / "metadata.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(str(INDEX_FILE))

        with open(METADATA_FILE, "r", encoding="utf-8") as f:
            self.metadata = json.load(f)

        self.model = SentenceTransformer(MODEL_NAME)

    def search(self, query: str, top_k: int = 5):
        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        ).astype("float32")

        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for score, idx in zip(scores[0], indices[0]):
            if idx == -1:
                continue

            doc = self.metadata[idx].copy()
            doc["score"] = float(score)
            results.append(doc)

        return results


if __name__ == "__main__":
    retriever = Retriever()

    query = "What is democracy?"
    results = retriever.search(query, top_k=5)

    for i, r in enumerate(results, start=1):
        print(f"\nResult {i}")
        print("Score:", round(r["score"], 4))
        print("Source:", r["source"])
        print("Title:", r["metadata"].get("title"))
        print("Text:", r["text"][:500])