
import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from pydantic import BaseModel

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

gemini = genai.Client(api_key=api_key)

BASE_DIR = Path(__file__).resolve().parent.parent

chroma = chromadb.PersistentClient(
    path=str(BASE_DIR / "chroma_db")
)

collection = chroma.get_collection(
    name="resolved_tickets"
)

app = FastAPI(
    title="AI Knowledge Base Search API",
    description="Find similar resolved support tickets using AI embeddings",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SearchRequest(BaseModel):
    query: str


@app.get("/")
def home():
    return {
        "message": "AI Knowledge Base Search API is running"
    }


@app.post("/search")
def search_tickets(request: SearchRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    try:
        # Convert user query into an embedding
        response = gemini.models.embed_content(
            model="gemini-embedding-001",
            contents=request.query
        )

        query_embedding = response.embeddings[0].values

        # Find the three closest resolved tickets
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=3
        )

        suggestions = []

        for i in range(len(results["ids"][0])):
            distance = results["distances"][0][i]

            suggestions.append({
                "ticket_id": results["ids"][0][i],
                "description": results["documents"][0][i],
                "similarity_score": round(
                    1 / (1 + distance), 4
                )
            })

        return {
            "query": request.query,
            "total_suggestions": len(suggestions),
            "suggestions": suggestions
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
