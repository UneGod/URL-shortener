from shortener import generate_random_slug
from database.crud import add_slug_to_database, get_url_from_db
from exceptions import NoLongUrl

async def generate_short_url(
        long_url: str,
) -> str:
    slug = generate_random_slug()
    await add_slug_to_database(
        slug, long_url
    )
    return slug


async def get_url_by_slug(slug: str) -> str:
    long_url = await get_url_from_db(slug)
    if not long_url:
        raise NoLongUrl()
    return long_url