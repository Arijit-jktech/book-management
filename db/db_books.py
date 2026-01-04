from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import HTTPException
from db.models.books import Book
from db.models.review import Review
from sqlalchemy import select, func

async def create_book(db, request):
    try:
        book = Book(
            id = request.id,
            title = request.title,
            author = request.author,
            genre = request.genre,
            year_published = request.year_published,
            summary = request.summary
        )
        db.add(book)
        await db.commit()
        await db.refresh(book)
        return book
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="book already exists")
    except SQLAlchemyError as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


async def get_all_books(db):
    try:
        result = await db.execute(select(Book))
        return result.scalars().all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


async def get_book(db, id: int):
    try:
        result = await db.execute(select(Book).where(Book.id == id))
        book = result.scalar_one_or_none()
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")
        return book
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


async def update_book(db, id: int, request):
    try:
        result = await db.execute(select(Book).where(Book.id == id))
        book = result.scalar_one_or_none()
        if not book:
            raise HTTPException(status_code=404, detail="book not found")

        book.title = request.title
        book.author = request.author
        book.genre = request.genre
        book.year_published = request.year_published
        book.summary = request.summary
        await db.commit()
        await db.refresh(book)
        return book
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="book already exists")
    except SQLAlchemyError as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")


async def delete_book(db, id: int):
    try:
        result = await db.execute(select(Book).where(Book.id == id))
        book = result.scalar_one_or_none()
        if not book:
            raise HTTPException(status_code=404, detail="Book not found")

        await db.delete(book)
        await db.commit()
        return {"detail": "book deleted"}
    except SQLAlchemyError as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

async def get_summary(db, id: int):
    try:
        result = await db.execute(select(Book).where(Book.id == id))
        summary  = result.scalar_one_or_none()
        if not summary:
            raise HTTPException(status_code=404, detail="Book not found")
        avg_result = await db.execute(
            select(func.avg(Review.rating)).where(Review.book_id == id)
        )
        avg_rating = avg_result.scalar()
        avg_rating = round(avg_rating, 2)
        return {
            'Summary': summary,
            'Average rating': avg_rating
        }
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")