"""Patchwork API: lists the open pull requests of a repository, suggests reviewers."""

import json
import sys

from .db import find_pull_requests
from .scoring import suggest_reviewers


def handle_request(repo, author=None, count=3):
    """Return the open pull requests' reviewer suggestions of a repository as JSON."""
    if author is None:
        author = "unknown"
    pulls = find_pull_requests(repo)
    return json.dumps(
        {"repo": repo, "suggestions": suggest_reviewers(pulls, author, count)}
    )


if __name__ == "__main__":
    print(handle_request(sys.argv[1]))
