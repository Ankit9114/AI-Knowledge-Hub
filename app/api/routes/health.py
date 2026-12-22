from fastapi import APIRouter

router = APIRouter(
    prefix="/api/v1",
    tags=["Health"]
)


@router.get("/health")
def health_check():
    return {
        "status": "success",
        "message": "AI Knowledge Hub API is running",
        "version": "1.0.0"
    }