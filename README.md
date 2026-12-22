# Jamile AI RAG

A Persian Retrieval-Augmented Generation (RAG) system designed for an intelligent website consultant.

## Overview

Jamile AI RAG is a Persian-language question-answering system that retrieves relevant information from a knowledge base and generates context-grounded responses.


## Architecture

1. User submits a question.
2. The question is converted into an embedding.
3. ChromaDB retrieves relevant documents.
4. Retrieved documents are assembled into context.
5. An LLM generates an answer.
6. A validation module checks the generated answer.
7. The agent returns the answer and review indicators.

### System Architecture

```mermaid
flowchart TD
    A["User Question"] --> B["FastAPI /chat"]
    B --> C["RAG Agent"]
    C --> D["Generate Query Embedding<br/>OpenRouter"]
    D --> E["Retrieve Documents<br/>ChromaDB"]
    E --> F["Build Retrieved Context"]
    E --> G["Estimate Retrieval Confidence"]
    F --> H{"Context Available?"}
    H -->|No| I["Fallback Answer<br/>needs_review = true"]
    H -->|Yes| J["Generate Answer<br/>OpenRouter LLM"]
    J --> K["Validate Answer Against Context"]
    G --> L["Combine Confidence + Validation"]
    K --> L
    L --> M["Set needs_review"]
    I --> N["Return Response"]
    M --> N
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

    pip install -r requirements.txt

Configure your API key in a local .env file:

    OPENROUTER_API_KEY=your_api_key_here

Never publish your actual API key.

## Running the API

    uvicorn src.api:app --reload

API documentation:

    http://127.0.0.1:8000/docs

## Running Tests

    python -m pytest tests -v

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
