
"""Utility functions for AI Development Toolkit."""

import re
from collections.abc import Iterator


def normalize_text(value: str) -> str:
    """Normalize whitespace in a text string."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")

    return " ".join(value.split())


def slugify(value: str) -> str:
    """Convert text into a URL-friendly slug."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")

    value = normalize_text(value).lower()
    value = re.sub(r"[^\w\s-]", "", value)
    value = re.sub(r"[\s_-]+", "-", value)

    return value.strip("-")


def chunked(items: list, size: int) -> Iterator[list]:
    """Split a list into smaller chunks."""
    if size <= 0:
        raise ValueError("size must be greater than zero")

    for index in range(0, len(items), size):
        yield items[index:index + size]
