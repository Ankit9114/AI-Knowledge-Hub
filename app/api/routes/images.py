
from fastapi import APIRouter, HTTPException, Query

from app.services.image_search_service import search_images

router = APIRouter(
    prefix="/api/v1/images",
    tags=["Image Search"]
)


@router.get("/search")
def image_search(
    q: str = Query(..., min_length=2, description="Image search query"),
    limit: int = Query(20, ge=1, le=50)
):
    try:
        images = search_images(
            query=q,
            max_results=limit
        )

        return {
            "status": "success",
            "query": q,
            "total": len(images),
            "images": images
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
