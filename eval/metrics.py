import json
from pathlib import Path
from difflib import SequenceMatcher

from retrieval.retriever import Retriever
from generation.generator import generate_answer


QA_FILE = Path("eval/qa_dataset.json")
RESULTS_FILE = Path("eval/eval_results.json")


def load_qa_dataset():
    with open(QA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize_text(text: str) -> str:
    return " ".join(text.lower().strip().split())


def similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, normalize_text(a), normalize_text(b)).ratio()


def evaluate():
    retriever = Retriever()
    dataset = load_qa_dataset()

    results = []
    retrieval_hits = 0
    answer_scores = []

    for i, item in enumerate(dataset, start=1):
        question = item["question"]
        expected_answer = item["answer"]
        expected_source = item["source"]

        retrieved = retriever.search(question, top_k=5)
        generated_answer = generate_answer(retrieved, question)

        retrieved_sources = [r["source"] for r in retrieved]
        retrieval_hit = expected_source in retrieved_sources if expected_source != "none" else True

        if retrieval_hit:
            retrieval_hits += 1

        answer_score = similarity(generated_answer, expected_answer)
        answer_scores.append(answer_score)

        result = {
            "id": i,
            "question": question,
            "expected_answer": expected_answer,
            "generated_answer": generated_answer,
            "expected_source": expected_source,
            "retrieved_sources": retrieved_sources,
            "retrieval_hit@5": retrieval_hit,
            "answer_similarity": round(answer_score, 4)
        }
        results.append(result)

        print("=" * 80)
        print(f"Question {i}: {question}")
        print(f"Expected source: {expected_source}")
        print(f"Retrieved sources: {retrieved_sources}")
        print(f"Retrieval hit@5: {retrieval_hit}")
        print(f"Answer similarity: {round(answer_score, 4)}")
        print(f"Generated answer: {generated_answer}")
        print()

    precision_at_5 = retrieval_hits / len(dataset)
    avg_answer_similarity = sum(answer_scores) / len(answer_scores)

    summary = {
        "total_questions": len(dataset),
        "precision@5": round(precision_at_5, 4),
        "average_answer_similarity": round(avg_answer_similarity, 4),
        "results": results
    }

    with open(RESULTS_FILE, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print("\nFINAL METRICS")
    print(f"Total questions: {len(dataset)}")
    print(f"Precision@5: {round(precision_at_5, 4)}")
    print(f"Average answer similarity: {round(avg_answer_similarity, 4)}")
    print(f"Saved results to: {RESULTS_FILE}")


if __name__ == "__main__":
    evaluate()