from fastapi import FastAPI
from router import books_router, user_router
from db.models.books import Book
from db.models.review import Review
from db.models.users import User
from db.database import engine, Base, init_db
from auth import authentication

app = FastAPI()

@app.on_event("startup")
async def startup():
    await init_db()
    
app.include_router(authentication.router)
app.include_router(books_router.router)
app.include_router(user_router.router)

@app.get("/",
        tags=['home'],
        summary="Home page",
        description="This API shows all books")
def index():
    return {"message": "Welcome to books Library"}



