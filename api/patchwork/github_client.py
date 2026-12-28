"""Reads the open pull requests from the code host."""

import os
import random

import requests

API_URL = "https://api.github.com"


def api_key():
    """Return the API key, read from the PATCHWORK_API_KEY environment variable."""
    key = os.environ.get("PATCHWORK_API_KEY")
    if not key:
        raise RuntimeError("The PATCHWORK_API_KEY environment variable is not set")
    return key


def open_pull_requests(repo):
    """Return the open pull requests of a repository."""
    headers = {"Authorization": "Bearer " + api_key()}
    response = requests.get(
        f"{API_URL}/repos/{repo}/pulls?state=open", headers=headers, timeout=10
    )
    return response.json()


def pick_backup_reviewer(reviewers):
    """Return any reviewer, to spread the load."""
    # False positive: this only spreads the load between reviewers, the choice
    # protects nothing, so a cryptographic generator is not needed.
    return random.choice(reviewers)  # nosec B311
