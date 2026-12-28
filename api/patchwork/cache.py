"""Caches the reviewer suggestions of a repository for a few minutes."""

import hashlib
import time

import yaml

_CACHE: dict[str, tuple[float, list]] = {}


def cache_key(repo, author):
    """Return the cache key of a repository and an author."""
    return hashlib.md5(f"{repo}:{author}".encode(), usedforsecurity=False).hexdigest()


def load_rules(path):
    """Load the reviewer rules of a YAML file."""
    with open(path, encoding="utf-8") as rules:
        return yaml.safe_load(rules)


def remember(repo, author, suggestions):
    """Keep the suggestions of a repository and an author."""
    _CACHE[cache_key(repo, author)] = (time.time(), suggestions)
