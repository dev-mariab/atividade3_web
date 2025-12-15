from fastapi import FastAPI
from database import engine, Base
from routers import posts, comments, likes, categories, search

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Plataforma de Comunidade - API")

app.include_router(posts.router)
app.include_router(comments.router)
app.include_router(likes.router)
app.include_router(categories.router)
app.include_router(search.router)
