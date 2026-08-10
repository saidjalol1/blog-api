from sqlalchemy import (
    Column, 
    Integer,  
    String, 
    Text, 
    DateTime, 
    ForeignKey )

from sqlalchemy.orm import relationship
from database import Base

class Category(Base):
    "Bazada har Kategoriyalarni jadvali: Maqolalar uchun"
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    category_name = Column(String(length=10), nullable=False)
    # Kategoriydan maqolalarni olish uchun 
    articles = relationship("Article", back_populates="category")

class Article(Base):
    """Bazada Maqolalar jadvali"""
    __tablename__ = "articles"

    id = Column(Integer, primary_key=True)
    title = Column(String(length=200), nullable=False)
    body = Column(Text, nullable=False)
    date_created = Column(DateTime, nullable=False)

    category_id = Column(Integer, ForeignKey('categories.id'), nullable=False)
    # Maqolani kategoriyasini olish uchun 
    category = relationship("Category", back_populates="articles")
