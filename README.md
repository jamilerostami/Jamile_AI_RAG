# Jamile AI RAG
![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688)
![ChromaDB](https://img.shields.io/badge/Vector_DB-ChromaDB-orange)
![RAG](https://img.shields.io/badge/AI-RAG-purple)
![Tests](https://img.shields.io/badge/Tests-7%20Passed-success)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
A Persian Retrieval-Augmented Generation (RAG) system designed for an intelligent website consultant.

## Overview

Jamile AI RAG is a Persian-language question-answering system that retrieves relevant information from a knowledge base and generates context-grounded responses.

The system aims to provide reliable answers based on retrieved information while identifying responses that may require further review.

## Architecture

The system follows a modular RAG architecture:

1. The user submits a question through the FastAPI endpoint.
2. The RAG agent generates a query embedding using OpenRouter.
3. ChromaDB retrieves relevant documents.
4. Retrieved documents are assembled into context.
5. Retrieval confidence is estimated independently.
6. If no context is available, the agent returns a fallback response and flags the result for review.
7. Otherwise, the LLM generates an answer based on the retrieved context.
8. The validator checks the generated answer against the retrieved context.
9. The agent combines retrieval confidence and validation results to determine whether the response should be flagged for review.

### System Architecture

```mermaid
flowchart TD
    A["User Question"] --> B["FastAPI /chat"]
    B --> C["RAG Agent"]
    C --> D["Generate Query Embedding"]
    D --> E["ChromaDB Retrieval"]
    E --> F["Build Context"]
    E --> G["Retrieval Confidence"]

    F --> H{"Context Available?"}

    H -->|No| I["Fallback Response"]
    I --> J["needs_review = true"]

    H -->|Yes| K["LLM Answer Generation"]
    K --> L["Answer Validation"]

    G --> M["Review Decision"]
    L --> M

    M --> N["Final Response"]
    J --> N
```

## Technologies

- Python
- FastAPI
- ChromaDB
- OpenRouter API
- NumPy
- Requests
- python-dotenv
- Pytest

## Project Structure

```text
Jamile_AI_RAG/
├── notebooks/
│   └── 01_rag_experiments.ipynb
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── answer_generator.py
│   ├── api.py
│   ├── embeddings.py
│   ├── retrieval.py
│   └── validator.py
├── tests/
│   ├── test_retrieval.py
│   └── test_validator.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Configure your API key in a local `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never publish your actual API key or `.env` file.

## Running the API

Start the FastAPI application:

```bash
uvicorn src.api:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

Run the automated tests:

```bash
python -m pytest tests -v
```

## Evaluation

The project includes development experiments covering:

- Semantic document retrieval
- Hybrid search strategies
- Alias-based retrieval
- Out-of-scope (OOS) query detection
- Retrieval ranking and relevance
- Context-grounded answer generation
- Heuristic answer validation

These experiments were conducted to explore retrieval quality and answer reliability.

Quantitative evaluation of all retrieval strategies and OOS detection methods is still ongoing.

## Current Status

- Core RAG modules implemented.
- Retrieval and validation modules tested.
- FastAPI application implemented.
- Seven automated tests passing.
- OpenRouter requests currently encounter HTTP 403 security-policy errors in the development environment.
- Full live end-to-end execution has not yet been verified.

## Limitations

- The current answer validator relies on lexical and numerical claim matching. It is a heuristic mechanism, not a complete semantic fact-checker.
- Retrieval confidence thresholds are experimental and require further calibration.
- Retrieval and OOS detection strategies need more comprehensive quantitative evaluation.

## Future Work

- Complete quantitative evaluation of retrieval strategies.
- Improve out-of-scope query detection.
- Enhance answer validation with semantic verification.
- Resolve OpenRouter connectivity issues and verify live end-to-end execution.
- Deploy the RAG backend using FastAPI on a dedicated server.
- Integrate the assistant with the WordPress website.

## Author

**Jamile Rostami**

AI Researcher | Persian NLP | RAG Systems
