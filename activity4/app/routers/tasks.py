import asyncio
from fastapi import APIRouter
from app.database.db import get_all_tasks

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)


@router.get("/")
async def list_tasks():
    tasks = await get_all_tasks()

    return {
        "total": len(tasks),
        "tasks": tasks
    }


# Before optimization: sequential asynchronous I/O
@router.get("/performance/before")
async def slow_tasks():
    results = []

    for number in range(5):
        await asyncio.sleep(0.2)
        results.append({"item": number + 1})

    return {
        "mode": "Sequential I/O",
        "results": results
    }


# After optimization: concurrent asynchronous I/O
@router.get("/performance/after")
async def optimized_tasks():
    results = await asyncio.gather(
        *[
            asyncio.sleep(0.2, result={"item": number + 1})
            for number in range(5)
        ]
    )

    return {
        "mode": "Concurrent I/O",
        "results": results
    }
