
# Jamile AI RAG

A Persian Retrieval-Augmented Generation (RAG) system designed for an intelligent website consultant.

## Overview

Jamile AI RAG is a Persian-language question-answering system that retrieves relevant information from a knowledge base and generates context-grounded responses.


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
9. The agent combines retrieval confidence and validation results to determine whether human review is needed.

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

- notebooks/
- src/
- tests/
- .env.example
- .gitignore
- requirements.txt
- README.md

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your API key in a local `.env` file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

Never publish your actual API key.

## Running the API

```bash
uvicorn src.api:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## Running Tests

```bash
python -m pytest tests -v
```

## Current Status

- Core RAG modules implemented.
- Retrieval and validation modules tested.
- FastAPI application implemented.
- Seven automated tests passing.
- OpenRouter requests currently encounter HTTP 403 security-policy errors in the development environment.
- Full live end-to-end execution has not yet been verified.

## Limitations

The current validator uses lexical and numerical claim matching. It is a heuristic mechanism, not a complete semantic fact-checker.

Retrieval confidence thresholds are experimental.

## Author

Jamile Rostami

AI Researcher | Persian NLP | RAG Systems
