from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Boolean, UniqueConstraint
from datetime import datetime
from database import Base

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True)

class Post(Base):
    __tablename__ = "posts"
    id = Column(Integer, primary_key=True)
    title = Column(String)
    content = Column(Text)
    author = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    category_id = Column(Integer, ForeignKey("categories.id"))

class Comment(Base):
    __tablename__ = "comments"
    id = Column(Integer, primary_key=True)
    content = Column(Text)
    author = Column(String)
    post_id = Column(Integer, ForeignKey("posts.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    hidden = Column(Boolean, default=False)

class Like(Base):
    __tablename__ = "likes"
    id = Column(Integer, primary_key=True)
    user = Column(String)
    post_id = Column(Integer, nullable=True)
    comment_id = Column(Integer, nullable=True)

    __table_args__ = (
        UniqueConstraint("user", "post_id", name="unique_post_like"),
        UniqueConstraint("user", "comment_id", name="unique_comment_like"),
    )
