from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Like
from auth import get_current_user
from dependencies import get_db

router = APIRouter(tags=["Likes"])

@router.post("/posts/{id}/like")
def like_post(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    like = Like(user=user["sub"], post_id=id)
    db.add(like)
    try:
        db.commit()
    except:
        raise HTTPException(400, "Like já existe")
    return {"liked": True}

@router.post("/comments/{id}/like")
def like_comment(id: int, db: Session = Depends(get_db), user=Depends(get_current_user)):
    like = Like(user=user["sub"], comment_id=id)
    db.add(like)
    try:
        db.commit()
    except:
        raise HTTPException(400, "Like já existe")
    return {"liked": True}
