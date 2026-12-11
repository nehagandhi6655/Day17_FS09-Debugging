from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.database.db import initialize_database
from app.routers import tasks, auth, ai


@asynccontextmanager
async def lifespan(app: FastAPI):
    await initialize_database()
    yield


app = FastAPI(
    title="Day 17 Activity 4 API",
    description="Async FastAPI with modular routers",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(ai.router)


@app.get("/")
async def home():
    return {
        "message": "Activity 4 API is running",
        "features": [
            "Modular routers",
            "Async database",
            "Performance optimization"
        ]
    }
