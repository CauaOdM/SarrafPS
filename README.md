# SarrafAI

**Personal AI. Local knowledge. Offline intelligence.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-000000?style=for-the-badge&logo=ollama&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6446?style=for-the-badge)
![Local AI](https://img.shields.io/badge/Local_AI-7C3AED?style=for-the-badge)
![RAG](https://img.shields.io/badge/RAG-2563EB?style=for-the-badge)

## Overview

SarrafAI is a local-first personal AI assistant designed to support software engineering, entrepreneurship, product development, and technical learning.

By combining locally hosted Large Language Models (LLMs) with Retrieval-Augmented Generation (RAG), SarrafAI transforms a personal document library into a searchable knowledge base, enabling contextualized conversations without relying on external AI APIs.

The project explores the intersection of artificial intelligence, software architecture, knowledge retrieval, and personal productivity.

## Core Features

- **Local inference:** LLM execution through Ollama.
- **Personal knowledge base:** semantic retrieval from personal documents.
- **Context-aware conversations:** session history and retrieved knowledge.
- **Real-time streaming:** progressive response generation.
- **Source attribution:** document and page references.
- **Modular architecture:** independent ingestion, retrieval, and prompt management.

## Architecture

```mermaid
flowchart LR
    A[PDF Documents] --> B[Document Processing]
    B --> C[Chunking]
    C --> D[Local Embeddings]
    D --> E[(ChromaDB)]

    F[User Query] --> G[Semantic Retrieval]
    E --> G
    G --> H[Context Construction]
    H --> I[Local LLM]
    I --> J[Streamed Response]
```

The architecture separates knowledge ingestion from conversational inference, allowing documents to be processed independently and retrieved at runtime.

## Tech Stack

| Component | Technology |
|---|---|
| Application | Python |
| Inference Engine | Ollama |
| Language Model | Qwen3 4B |
| Embedding Model | Qwen3 Embedding 0.6B |
| Vector Database | ChromaDB |
| AI Framework | LangChain |

## Getting Started

### Prerequisites

- Python
- Git
- [Ollama](https://ollama.com/download)

### Installation

Clone the repository and create a virtual environment:

```bash
git clone https://github.com/CauaOdM/SarrafPS
cd SarrafPS

python -m venv .venv
source .venv/Scripts/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Download the required models:

```bash
ollama pull qwen3:4b
ollama pull qwen3-embedding:0.6b
```

### Knowledge Base

Add your PDF documents to the `data/` directory.

With Ollama running, generate the vector database:

```bash
python ingestion.py
```

### Run

```bash
python main.py
```

## Design Principles

- **Privacy-first:** personal documents are processed locally.
- **Offline-first:** designed to operate without internet access after setup.
- **Modularity:** independent and replaceable application components.
- **Extensibility:** designed to evolve toward a tool-enabled personal AI agent.

## Author

**Cauã Sarraf**

Computer Engineering student at Insper, interested in artificial intelligence, software engineering, entrepreneurship, and product development.

---

*Building a personal intelligence system, one iteration at a time.*
