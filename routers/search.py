from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Post
from dependencies import get_db

router = APIRouter(prefix="/posts", tags=["Search"])

@router.get("/search")
def search_posts(q: str, db: Session = Depends(get_db)):
    return db.query(Post).filter(
        (Post.title.contains(q)) | (Post.content.contains(q))
    ).all()
