import string
from secrets import choice

aplph: str = string.ascii_letters + string.digits

def generate_random_slug() -> str:
    """returns slug"""
    slug: str = ""

    for _ in range(6):
        slug += choice(aplph)
    return slug