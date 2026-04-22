import json
from collections import Counter

with open("data/processed/documents.json", "r", encoding="utf-8") as f:
    docs = json.load(f)

print("Total chunks:", len(docs))
print("Types:", Counter(d["type"] for d in docs))
print("Sources:", Counter(d["source"] for d in docs))

for d in docs[:5]:
    print("\n---")
    print(d["chunk_id"])
    print(d["source"])
    print(d["metadata"])
    print(d["text"][:300])