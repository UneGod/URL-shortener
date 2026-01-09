from shortener import generate_random_slug
from database.crud import add_slug_to_database, get_url_from_db
from exceptions import NoLongUrl
from sqlalchemy.ext.asyncio import AsyncSession


async def generate_short_url(
        long_url: str,
        session: AsyncSession,
) -> str:
    slug = generate_random_slug()
    await add_slug_to_database(
        slug, long_url, session
    )
    return slug

    for attempt in range(5):
        try:
            slug = await _generate_slug_and_add_to_db()
            return slug
        except Exception as ex:
            if attempt == 4:
                raise Exception from ex
    return slug

async def get_url_by_slug(slug: str, session: AsyncSession) -> str:
    long_url = await get_url_from_db(slug)
    if not long_url:
        raise NoLongUrl()
    return long_url