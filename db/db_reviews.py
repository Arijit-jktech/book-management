from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from fastapi import HTTPException
from db.models.review import Review

# Add a review for a book.

async def add_review(db, book_id: int, request, current_user):
    try:
        review = Review(
            book_id = book_id,
            user_id= current_user.id,   
            review_text = request.review_text,
            rating = request.rating
        )
        db.add(review)
        await db.commit()
        await db.refresh(review)
        return review
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=400, detail="Review already exists")
    except SQLAlchemyError as e:
        await db.rollback()
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")

# Retrieve all reviews for books

async def get_all_reviews(db, book_id: int):
    try:
        result = await db.execute(select(Review).where(Review.book_id == book_id))
        return result.scalars().all()
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")