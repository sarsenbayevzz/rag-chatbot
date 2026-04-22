# RAG Chatbot for Political Science Documents

## Project Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot designed to answer user questions based only on uploaded Political Science study materials.

The system searches through course files such as:

- PowerPoint presentations (.pptx)
- Word documents (.docx)

Then it retrieves the most relevant text chunks and generates an answer using an LLM.

The chatbot helps students quickly find definitions, concepts, and explanations from academic materials.

## Main Features

- Upload and process study materials
- Semantic search using embeddings
- Vector database retrieval (FAISS)
- LLM-generated answers
- Source citation support
- Streamlit web interface
- Evaluation system with QA dataset

## Technologies Used

- Python
- LangChain
- FAISS
- Sentence Transformers
- HuggingFace Transformers
- Streamlit

## Installation

```bash
pip install -r requirements.txt
```

## Run Project

```bash
python scripts/ingest.py
streamlit run ui/app.py
```

## Evaluation Results

- Total Questions: 30
- Precision@5: 1.0000
- Average Answer Similarity: 0.5372
