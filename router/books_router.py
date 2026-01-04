from fastapi import APIRouter, Depends
from typing import Optional, List
from schemas import BookBase
from sqlalchemy.ext.asyncio import AsyncSession
from db.database import get_db
from db import db_books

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
async def get_all_books(db: AsyncSession = Depends(get_db)):
    return await db_books.get_all_books(db)


# Retrieve a specific book by its ID.
@router.get("/{id}",
        summary="Retrieve book by ID",
        description="This API Retrieve book by ID",
        response_model=BookBase)
async def get_book(id: int, db: AsyncSession = Depends(get_db)):
    return await db_books.get_book(db, id)

# Update a book's information by its ID.
@router.put("/{id}",
        summary="Update book by ID",
        description="This API Update book by ID",
        response_model=BookBase)
async def update_book(
    id: int,
    request: BookBase,
    db: AsyncSession = Depends(get_db)
):
    return await db_books.update_book(db, id, request)

# Delete a book by its ID.
@router.delete("/{id}",
        summary="Delete book by ID",
        description="This API Delete book by ID",)
async def delete_book(id: int, db: AsyncSession = Depends(get_db)):
    return await db_books.delete_book(db, id)
