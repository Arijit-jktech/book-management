from fastapi import APIRouter, Depends
from typing import Optional, List
from schemas import BookBase, ReviewBase, ReviewDisplay, BookSummary
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db
from db import db_books, db_reviews
from auth.oauth2 import oauth2_scheme
from schemas import UserBase
from auth.oauth2 import get_current_user

router = APIRouter(
    prefix='/books',
    tags=["Books"]
)

# Add a new book.
@router.post("/",
            summary="Create books",
            description="This API creates book")
async def create_book(
    request: BookBase,
    db: AsyncSession = Depends(get_db)
):
    return await db_books.create_book(db, request)


# Retrieve all books.
@router.get("/",
        summary="Retrieve all books",
        description="This API Retrieve all books",
        response_model=List[BookBase])
async def get_all_books(db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_books.get_all_books(db)


# Retrieve a specific book by its ID.
@router.get("/{id}",
        summary="Retrieve book by ID",
        description="This API Retrieve book by ID",
        response_model=BookBase)
async def get_book(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_books.get_book(db, id)

# Update a book's information by its ID.
@router.put("/{id}",
        summary="Update book by ID",
        description="This API Update book by ID",
        response_model=BookBase)
async def update_book(
    id: int,
    request: BookBase,
    db: AsyncSession = Depends(get_db),
    current_user: UserBase = Depends(get_current_user)
):
    return await db_books.update_book(db, id, request)

# Delete a book by its ID.
@router.delete("/{id}",
        summary="Delete book by ID",
        description="This API Delete book by ID",)
async def delete_book(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_books.delete_book(db, id)

#---------------------------------------------------------------------

# Add review to a book 
@router.post("/{id}/reviews",
        summary="Add review for a Book",
        description="Add review for a Book",
        response_model=ReviewDisplay)
async def add_review(id: int, request: ReviewBase ,db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_reviews.add_review(db, id, request, current_user)

# Get all reviews of book by id
@router.get("/{id}/reviews",
                        summary="Get all reviews for a book",
                        description="All reviews for a book",
                        response_model=List[ReviewDisplay])
async def list_reviews(
    id: int,
    db: AsyncSession = Depends(get_db),
    current_user: UserBase = Depends(get_current_user)
):
    return await db_reviews.get_all_reviews(db, id)

# Get Summary of a book by its ID.
@router.get("/{id}/summary",
        summary="Get Summary of a book by its ID.",
        description="This API Retrieve summary of a book by its ID.",
        )#response_model=BookSummary)
async def get_book(id: int, db: AsyncSession = Depends(get_db), current_user: UserBase = Depends(get_current_user)):
    return await db_books.get_summary(db, id)