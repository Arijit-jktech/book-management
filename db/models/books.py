from sqlalchemy import Column, Integer, String, Text
from db.database import Base  
from sqlalchemy.orm import relationship

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
    genre = Column(String(100))
    year_published = Column(Integer)
    summary = Column(String(255), nullable=False)
    reviews = relationship("Review", back_populates="book")


