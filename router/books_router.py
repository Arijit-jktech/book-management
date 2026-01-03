from fastapi import APIRouter,status, Response
from typing import Optional

router = APIRouter(
    prefix='/books',
    tags=["Books"]
)

"""Query paramenter"""

@router.get("/all",
        summary="Retrieve all books",
        description="This API Retrieve all books")
def get_all_books(page: int = 1, page_size: Optional[int] = None):
    return {"message": f"All {page_size} blogs on page {page}"}
