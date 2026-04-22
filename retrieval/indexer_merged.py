from pathlib import Path

import faiss
import numpy as np


PROCESSED_DIR = Path("data/processed")
EMBEDDINGS_FILE = PROCESSED_DIR / "embeddings_merged.npy"
INDEX_FILE = PROCESSED_DIR / "faiss_merged.index"


def build_faiss_index():
    embeddings = np.load(EMBEDDINGS_FILE).astype("float32")

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    faiss.write_index(index, str(INDEX_FILE))

    print(f"FAISS index built with {index.ntotal} vectors")
    print(f"Saved index to: {INDEX_FILE}")


if __name__ == "__main__":
    build_faiss_index()