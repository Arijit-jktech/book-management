from sqlalchemy.orm import relationship
from sqlalchemy import Column, ForeignKey, Integer, String, Text
from db.database import Base  

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    user_id = Column(Integer, nullable=False)
    review_text = Column(String(255), nullable=False)
    rating = Column(Integer)

    book = relationship("Book", back_populates="reviews")
