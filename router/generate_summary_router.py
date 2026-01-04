from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db
from db import db_books
from auth.oauth2 import oauth2_scheme
from schemas import UserBase
from auth.oauth2 import get_current_user
from db import db_summary

router = APIRouter(
    prefix='/generate-summary',
    tags=["Generate-summary"]
)

# Get Summary of a book by its Book id.
@router.post("/{id}",
        summary="Get Summary of a book by its ID.",
        description="This generate summary of book by ID",
        )
async def get_book(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_summary.get_summary_content(db, id)