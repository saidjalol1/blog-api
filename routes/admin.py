from fastapi import APIRouter, Depends
from models import Article
from pydantic import BaseModel
from typing import Text
from datetime import datetime

from database import get_db
from sqlalchemy.orm import Session

admin_routes = APIRouter()


class ArticleCreate(BaseModel):
    title: str
    body: Text
    date_created: datetime
    category_id : int


@admin_routes.post("/post-article/")
def post_article(article:ArticleCreate, db: Session = Depends(get_db)):
    # Maqola yaratish 
    try:
        new_article = Article(**article.model_dump())
        db.add(new_article)
        db.commit()
        return {"message":"Posted !"}
    except Exception as error:
        return {"error":str(error)}