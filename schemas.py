from pydantic import BaseModel, ConfigDict, Field

class UserBase(BaseModel):
    username: str
    email: str
    password: str

class UserDisplay(BaseModel):
    username: str
    email: str
    
    model_config = ConfigDict(from_attributes=True)

class BookBase(BaseModel):
    id : str
    title : str
    author : str
    genre : str
    year_published : int
    summary : str

class ReviewBase(BaseModel):
    review_text : str
    rating : int = Field(..., ge=0, le=10)

class ReviewDisplay(BaseModel):
    id : int
    book_id : int
    user_id : int
    review_text : str
    rating : int 
    
    model_config = ConfigDict(from_attributes=True)

class BookSummary(BaseModel):
    summary: str
    average_rating : float
