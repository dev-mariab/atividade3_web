from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Category
from schemas import CategoryCreate
from auth import get_current_user
from dependencies import get_db

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/")
def create_category(data: CategoryCreate, db: Session = Depends(get_db), user=Depends(get_current_user)):
    if user["role"] != "ADMIN":
        raise HTTPException(403)
    category = Category(name=data.name)
    db.add(category)
    db.commit()
    return category
