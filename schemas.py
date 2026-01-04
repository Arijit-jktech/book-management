from typing import Text
from pydantic import BaseModel, ConfigDict

class UserBase(BaseModel):
    username: str
    email: str
    password: str

class UserDisplay(BaseModel):
    username: str
    email: str
    
    model_config = ConfigDict(from_attributes=True)

class BookBase(BaseModel):
    title : str
    author : str
    genre : str
    year_published : int
    summary : str