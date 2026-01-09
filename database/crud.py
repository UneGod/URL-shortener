from database.db import new_session
from database.models import ShortURL
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession


async def add_slug_to_database(
        slug: str,
        long_url: str,
        session: AsyncSession,
):
    new_slug = ShortURL(
        slug=slug,
        long_url=long_url,
    )
    session.add(new_slug)
    await session.commit()

async def get_url_from_db(slug: str) -> str | None:
    async with new_session() as session:
        query = select(ShortURL).filter_by(slug=slug)
        result = await session.execute(query)
        res: ShortURL | None = result.scalar_one_or_none()
        return res.long_url if res.long_url else None
    