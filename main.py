from fastapi import FastAPI
from router import books_router, user_router, generate_summary_router
from db.models.books import Book
from db.models.review import Review
from db.models.users import User
from db.database import engine, Base, init_db
from auth import authentication
import uvicorn

app = FastAPI()

@app.on_event("startup")
async def startup():
    await init_db()
    
app.include_router(authentication.router)
app.include_router(books_router.router)
app.include_router(user_router.router)
app.include_router(generate_summary_router.router)

@app.get("/",
        tags=['home'],
        summary="Home page",
        description="This API shows all books")
def index():
    return {"message": "Welcome to books Library"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

