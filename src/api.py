import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from chromadb import PersistentClient
from pathlib import Path

from .agent import run_agent


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parents[1]

client = PersistentClient(path=str(PROJECT_ROOT / "chroma_db"))
collection = client.get_collection(name="jamile_services")


app = FastAPI(
    title="Jamile Persian RAG API",
    description="Persian AI Assistant for Jamile Rostami Website",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=1000,
        description="User question in Persian"
    )


@app.get("/")
def home():
    return {"message": "Jamile RAG API is running."}


@app.post("/chat")
def chat(request: ChatRequest):
    try:
        return run_agent(request.query, collection)

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        logger.exception("Error while processing chat request")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred. Please try again later."
        )