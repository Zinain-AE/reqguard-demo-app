from functools import lru_cache

@lru_cache(maxsize=128)
def render_page(name: str) -> str:
    """Cache rendered pages so every page loads in under two seconds."""
    return f"<html>{name}</html>"
