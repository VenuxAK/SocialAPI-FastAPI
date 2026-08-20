from fastapi import FastAPI,HTTPException

from app.schema import Post

from app.db import Post, create_db_and_tables, get_async_session

from sqlalchemy.ext.asyncio import AsyncSession
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yeild


app = FastAPI(lifespan=lifespan)

@app.get("/")
def root():
    return {"status": "ok"}

posts = {}

@app.get("/posts")
def get_all_posts(limit: int = 5) -> dict:
    if limit:
        return list(posts.keys())[:limit]

    return posts

@app.get("/posts/{id")
def get_post(id: int) -> dict:
    if id not in posts:
        raise HTTPException(404, "Post Not Found")

    return posts.get(id)


@app.post("/posts")
def create_post(post: Post) -> dict:
    return post


