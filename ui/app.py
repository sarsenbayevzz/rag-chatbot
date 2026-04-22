import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st

from retrieval.retriever import Retriever
from generation.generator import generate_answer


st.set_page_config(page_title="Political Science RAG Chatbot", layout="wide")

st.title("Political Science RAG Chatbot")
st.write("Ask questions about political science documents.")


@st.cache_resource
def load_retriever():
    return Retriever()


def format_sources(results):
    seen = set()
    sources = []

    for r in results:
        source = r["source"]
        title = r.get("metadata", {}).get("title", "")
        key = (source, title)

        if key not in seen:
            seen.add(key)
            sources.append({
                "source": source,
                "title": title,
                "score": round(r["score"], 4)
            })

    return sources


retriever = load_retriever()

question = st.text_input("Enter your question:")

if st.button("Ask") and question.strip():
    with st.spinner("Retrieving and generating answer..."):
        results = retriever.search(question, top_k=5)
        answer = generate_answer(results, question)
        sources = format_sources(results)

    st.subheader("Answer")
    st.write(answer)

    is_refusal = "I cannot find this in the provided documents." in answer

    if not is_refusal:
        st.subheader("Sources")
        for s in sources:
            st.write(f"- **{s['source']}** | {s['title']} | score={s['score']}")

        with st.expander("Retrieved Chunks"):
            for i, r in enumerate(results, start=1):
                st.markdown(f"### Chunk {i}")
                st.write(f"**Source:** {r['source']}")
                st.write(f"**Title:** {r.get('metadata', {}).get('title', '')}")
                st.write(f"**Score:** {round(r['score'], 4)}")
                st.write(r["text"])
                st.markdown("---")