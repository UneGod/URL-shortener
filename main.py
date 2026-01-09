from fastapi import FastAPI, Body, status, HTTPException
from contextlib import asynccontextmanager
from database.db import engine
from database.models import Base
from service import generate_short_url, get_url_by_slug
from fastapi.responses import RedirectResponse
from exceptions import NoLongUrl

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/short_url")
async def generate_url(
    long_url: str = Body(embed=True),
    
) -> str:
    """generate short url"""
    new_slug = await generate_short_url(long_url)
    return 

@app.get("/{code}")
async def redirect_to_url(slug: str) -> str:
    """redirect"""
    try:
        long_url = await get_url_by_slug(slug)
    except NoLongUrl:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No url found!")
    return RedirectResponse(url=long_url, status_code=status.HTTP_302_FOUND)