from fastapi import FastAPI, Body, status, HTTPException, Depends
from contextlib import asynccontextmanager
from database.db import engine, new_session
from database.models import Base
from service import generate_short_url, get_url_by_slug
from fastapi.responses import RedirectResponse
from exceptions import NoLongUrl
import uvicorn
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Annotated, AsyncGenerator

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with new_session() as session:
        yield session

@app.post("/short_url")
async def generate_slug(
    long_url: Annotated[str, Body(embed=True)],
    session: Annotated[AsyncSession, Depends(get_session)],

):
    """generate short url"""
    new_slug = await generate_short_url(long_url, session)
    return {"slug": new_slug}

@app.get("/{slug}")
async def redirect_to_url(slug: str, session: Annotated[AsyncSession, Depends(get_session)]):
    """redirect"""
    try:
        long_url = await get_url_by_slug(slug, session)
    except NoLongUrl:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No url found!")
    return RedirectResponse(url=long_url, status_code=status.HTTP_302_FOUND)

if __name__ == '__main__':
    uvicorn.run(app)
