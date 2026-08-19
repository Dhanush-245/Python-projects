from pathlib import Path

from .config import CATEGORIES, DEFAULT_CATEGORY


def categorize(path: str | Path) -> str:
    """Return the destination category for a file extension."""
    suffix = Path(path).suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return DEFAULT_CATEGORY
