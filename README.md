# RAG Chatbot for Political Science Documents

## Overview

RAG Chatbot for Political Science Documents is a Python-based retrieval-augmented generation application for answering questions from a local collection of Political Science course materials. The project ingests `.pptx` lecture files and `.docx` reference documents, converts them into searchable chunks, builds sentence-transformer embeddings, indexes them with FAISS, retrieves the most relevant chunks for a user question, and sends the retrieved context to a Groq-hosted chat model.

The application includes both a command-line chatbot and a Streamlit web interface.

## Features

- Parse PowerPoint lecture files and Word documents from `data/raw`.
- Create document chunks with source metadata and slide or title information.
- Generate normalized semantic embeddings with `sentence-transformers/all-MiniLM-L6-v2`.
- Build FAISS inner-product indexes for similarity search.
- Retrieve the top matching document chunks for a question.
- Generate grounded answers with source citations through the Groq API.
- Run as a CLI chatbot or a Streamlit web app.
- Evaluate retrieval and answer similarity with a local QA dataset.
- Support an alternate merged-slide chunking pipeline.

## Technology Stack

- Python 3.12
- Streamlit
- Groq Python SDK
- python-dotenv
- python-docx
- python-pptx
- sentence-transformers
- FAISS
- NumPy
- pandas
- tqdm

## Architecture

The project follows a simple RAG pipeline:

1. Ingestion reads supported files from `data/raw`.
2. Loaders extract text from `.pptx` and `.docx` files.
3. Embedding scripts encode extracted chunks with a sentence-transformer model.
4. Indexing scripts store vectors in FAISS indexes under `data/processed`.
5. Retriever classes load the FAISS index and metadata, then return the most relevant chunks.
6. The generator builds a strict context-only prompt and calls the configured Groq model.
7. CLI, Streamlit, and evaluation entry points reuse the retriever and generator modules.

## Project Structure

```text
.
├── data/
│   ├── raw/                    # Source PPTX and DOCX study materials
│   └── processed/              # Generated chunks, embeddings, metadata, and FAISS indexes
├── eval/
│   ├── metrics.py              # Evaluation for regular chunking
│   ├── metrics_merged.py       # Evaluation for merged-slide chunking
│   └── qa_dataset.json         # Local QA evaluation dataset
├── generation/
│   └── generator.py            # Prompt construction and Groq chat completion
├── ingest/
│   ├── docx_loader.py          # DOCX parsing
│   ├── ppt_loader.py           # PPTX slide parsing
│   ├── ppt_loader_merged.py    # PPTX merged-slide parsing
│   ├── pipeline.py             # Regular ingestion pipeline
│   └── pipeline_merged.py      # Merged-slide ingestion pipeline
├── retrieval/
│   ├── embedder.py             # Regular embedding generation
│   ├── embedder_merged.py      # Merged embedding generation
│   ├── indexer.py              # Regular FAISS index builder
│   ├── indexer_merged.py       # Merged FAISS index builder
│   ├── retriever.py            # Regular retriever
│   └── retriever_merged.py     # Merged retriever
├── ui/
│   └── app.py                  # Streamlit application
├── main.py                     # Command-line chatbot
├── pypy.py                     # Utility for inspecting processed chunks
├── requirements.txt
└── Technical report.pdf
```

## Prerequisites

- Python 3.12 or compatible Python 3.x version
- A Groq API key
- Local source documents in `data/raw`

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration

Create a local `.env` file from the example:

```bash
cp .env.example .env
```

Set the required values:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

The `.env` file is intentionally ignored by Git.

## Running the Project

If `data/processed/faiss.index` and `data/processed/metadata.json` already exist, start the CLI chatbot with:

```bash
python main.py
```

Start the Streamlit interface with:

```bash
streamlit run ui/app.py
```

## Build Instructions

This project does not have a compiled build step. To rebuild the retrieval assets from the raw documents, run:

```bash
python -m ingest.pipeline
python -m retrieval.embedder
python -m retrieval.indexer
```

To build the alternate merged-slide assets, run:

```bash
python -m ingest.pipeline_merged
python -m retrieval.embedder_merged
python -m retrieval.indexer_merged
```

## Testing and Evaluation

There is no automated unit test suite in the current repository. The project includes evaluation scripts that use `eval/qa_dataset.json`:

```bash
python -m eval.metrics
python -m eval.metrics_merged
```

The current checked-in evaluation summaries report:

- Regular chunking: Precision@5 `1.0000`, average answer similarity `0.5372`
- Merged-slide chunking: see `eval/eval_results_merged.json`

## Deployment

No deployment configuration is included. The Streamlit app can be deployed to a Python-capable environment after configuring the required Groq environment variables and ensuring the processed FAISS assets are available.

## Screenshots

Screenshots are not included yet.

## Roadmap

- Add automated tests for ingestion, retrieval, and prompt construction.
- Add a reproducible configuration file for model names and paths.
- Add deployment instructions for a selected hosting platform.
- Add screenshots of the Streamlit interface.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for development and pull request guidelines.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
