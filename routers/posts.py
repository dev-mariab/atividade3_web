from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Post, Like
from schemas import PostCreate
from auth import get_current_user
from dependencies import get_db

router = APIRouter(prefix="/posts", tags=["Posts"])

@router.post("/")
def create_post(data: PostCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = Post(**data.dict(), author=user["sub"])
    db.add(post)
    db.commit()
    return post

@router.get("/")
def list_posts(limit: int = 10, offset: int = 0, db: Session = Depends(get_db)):
    return db.query(Post).offset(offset).limit(limit).all()

@router.put("/{id}")
def update_post(id: int, data: PostCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = db.query(Post).get(id)
    if not post:
        raise HTTPException(404)
    if post.author != user["sub"] and user["role"] not in ["MODERATOR", "ADMIN"]:
        raise HTTPException(403)
    post.title = data.title
    post.content = data.content
    db.commit()
    return post

@router.delete("/{id}")
def delete_post(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    post = db.query(Post).get(id)
    if not post:
        raise HTTPException(404)
    if post.author != user["sub"] and user["role"] != "ADMIN":
        raise HTTPException(403)
    db.delete(post)
    db.commit()
    return {"deleted": True}
