from retrieval.retriever import Retriever
from generation.generator import generate_answer


def format_sources(results):
    seen = set()
    sources = []

    for r in results:
        source_name = r["source"]
        title = r.get("metadata", {}).get("title", "")

        key = (source_name, title)
        if key not in seen:
            seen.add(key)
            if title:
                sources.append(f"- {source_name} | {title}")
            else:
                sources.append(f"- {source_name}")

    return "\n".join(sources)


def main():
    retriever = Retriever()

    print("Political Science RAG Chatbot")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Your question: ").strip()

        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        if not question:
            print("Please enter a question.\n")
            continue

        results = retriever.search(question, top_k=5)
        answer = generate_answer(results, question)

        print("\nAnswer:")
        print(answer)

        if "I cannot find this in the provided documents." not in answer:
            print("\nSources:")
            print(format_sources(results))
        print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    main()