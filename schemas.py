from pydantic import BaseModel
from datetime import datetime

class PostCreate(BaseModel):
    title: str
    content: str
    category_id: int

class CommentCreate(BaseModel):
    content: str

class CategoryCreate(BaseModel):
    name: str

class PostOut(BaseModel):
    id: int
    title: str
    content: str
    author: str
    created_at: datetime
