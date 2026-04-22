import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("GROQ_MODEL")


def build_prompt(context_chunks, question):
    context_text = ""

    for i, chunk in enumerate(context_chunks):
        source = chunk["source"]
        title = chunk.get("metadata", {}).get("title", "")
        text = chunk["text"]
        context_text += f"[{source} | {title}]\n{text}\n\n"

    system_prompt = """You are a strict RAG assistant.

Answer ONLY using the provided context.
Do NOT use external knowledge.
Do NOT make up facts.

You may paraphrase and summarize the retrieved context, but you must preserve the original meaning.
Do not copy long passages verbatim unless necessary.
For every factual claim, include a citation in square brackets using the source filename.

If the answer is not clearly supported by the context, say EXACTLY:
"I cannot find this in the provided documents."

Keep the answer clear, concise, and natural.
"""

    user_prompt = f"""
Context:
{context_text}

Question:
{question}
"""

    return system_prompt, user_prompt


def generate_answer(context_chunks, question):
    system_prompt, user_prompt = build_prompt(context_chunks, question)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content