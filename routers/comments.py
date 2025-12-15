from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Comment
from schemas import CommentCreate
from auth import get_current_user
from dependencies import get_db

router = APIRouter(tags=["Comments"])

@router.post("/posts/{post_id}/comments")
def create_comment(post_id: int, data: CommentCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    comment = Comment(
        content=data.content,
        post_id=post_id,
        author=user["sub"]
    )
    db.add(comment)
    db.commit()
    return comment

@router.put("/comments/{id}/hide")
def hide_comment(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user["role"] not in ["MODERATOR", "ADMIN"]:
        raise HTTPException(403)
    comment = db.query(Comment).get(id)
    comment.hidden = True
    db.commit()
    return comment
