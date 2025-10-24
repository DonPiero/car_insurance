from fastapi import APIRouter
from starlette.responses import JSONResponse

router = APIRouter(prefix="/health", tags=["health"])

@router.get("/")
async def health_check():
    return JSONResponse(content={"status": "ok"}, status_code=200)
