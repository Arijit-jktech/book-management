import json
from sqlalchemy.future import select
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, Body
from db.models.books import Book
from ollama import Client

client = Client(
    host="http://localhost:11434"
)

# Generate a summary for a given book content.

async def get_summary_content(db, id: int) -> str:
    try:
        result = await db.execute(select(Book).where(Book.id == id))
        summary  = result.scalar_one_or_none()
        if not summary:
            raise HTTPException(status_code=404, detail="Book not found")
        content = {
            "title": summary.title,
            "author": summary.author,
            "year_published": summary.year_published,
            "genre": summary.genre,
            "summary": summary.summary,
        }
        return client.chat(model="llama2:latest", messages=[
                {
                    "role": "system",
                    "content": "You are a book profession adviser."
                },
                {
                    "role": "user",
                    "content": f"Summarize the following book content :\n{json.dumps(content)}"
                }
            ]).message.content
    except SQLAlchemyError as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    