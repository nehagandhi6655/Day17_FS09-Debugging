from fastapi import APIRouter

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)

@router.get("/status")
async def ai_status():
    return {
        "message": "AI router is working",
        "status": "active"
    }
