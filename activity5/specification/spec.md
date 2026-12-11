# Mini-Project 2: AI Knowledge-Base Search

## Objective
Build an AI-powered knowledge-base search feature that suggests
similar resolved support tickets for a new support ticket.

## Functional Requirements
1. Store resolved support tickets.
2. Generate text embeddings for ticket descriptions.
3. Store embeddings in ChromaDB.
4. Accept a new ticket description through FastAPI.
5. Retrieve the top 3 similar resolved tickets.
6. Display ticket IDs, descriptions and similarity scores.
7. Build a React interface for searching similar tickets.

## Evaluation Requirements
1. Prepare 10 test queries.
2. Manually evaluate retrieval relevance.
3. Target at least 7 relevant queries out of 10.
4. Measure API p95 latency.
5. Target local p95 latency below 1.5 seconds.
6. Write pytest tests.

## Technology Stack
- Python
- FastAPI
- Google Gemini Embeddings
- ChromaDB
- React
- pytest
