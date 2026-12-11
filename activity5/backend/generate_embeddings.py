
import json
import os

import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=api_key)

with open("data/resolved_tickets.json", "r", encoding="utf-8") as file:
    tickets = json.load(file)

chroma = chromadb.PersistentClient(path="chroma_db")

collection = chroma.get_or_create_collection(
    name="resolved_tickets"
)

for ticket in tickets:
    text = (
        ticket["title"] + ". "
        + ticket["description"] + ". "
        + ticket["resolution"]
    )

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    embedding = response.embeddings[0].values

    collection.upsert(
        ids=[ticket["id"]],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{
            "title": ticket["title"],
            "status": ticket["status"]
        }]
    )

print("Embedding generation completed!")
print("Total stored embeddings:", collection.count())
