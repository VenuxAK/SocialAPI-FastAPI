from fastapi import FastAPI,HTTPException, UploadFile, Form, Depends, File

from app.schema import Post, PostResponse

from app.db import Post, create_db_and_tables, get_async_session

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import Select
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield


app = FastAPI(lifespan=lifespan)

@app.post("/upload")
async def upload(
        file: UploadFile = None,
        caption: str = Form(""),
        session: AsyncSession = Depends(get_async_session)
):

    post = Post(
        caption=caption,
        url="dummy url",
        file_type="photo",
        file_name="dummy name"
    )

    session.add(post)
    await session.commit()
    await session.refresh(post)
    return post


@app.get("/feeds")
async def feed(
        session: AsyncSession = Depends(get_async_session)
):
    result = await session.execute(Select(Post).order_by(Post.created_at.desc()))
    posts = [row[0] for row in result.all()]

    posts_data = []
    for post in posts:
        posts_data.append(
            {
                "id": str(post.id),
                "caption": post.caption,
                "url": post.url,
                "file_name": post.file_name,
                "created_at": post.created_at.isoformat(),
            }
        )

    return { "posts": posts_data }

