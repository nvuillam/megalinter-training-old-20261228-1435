"""Tests of test_scoring."""

import importlib
import json

from patchwork.scoring import review_label, suggest_reviewers


def test_author_is_never_suggested():
    """The author is never suggested."""
    pulls = [(1, "Fix login", "maya"), (2, "Add page", "tomas")]
    assert "maya" not in suggest_reviewers(pulls, "maya")


def test_at_most_three_reviewers():
    """Three reviewers are suggested at most by default."""
    pulls = [(n, "Change", name) for n, name in enumerate(["a", "b", "c", "d", "e"])]
    assert len(suggest_reviewers(pulls, "z")) <= 3


def test_review_label_shows_the_count():
    """The label shows the count."""
    assert review_label(3) == "Reviews: 3"


def test_number_of_reviewers_is_configurable():
    """The number of suggestions can be changed."""
    pulls = [(n, "Change", name) for n, name in enumerate(["a", "b", "c", "d", "e"])]
    assert len(suggest_reviewers(pulls, "z", 2)) == 2
    assert len(suggest_reviewers(pulls, "z", 5)) == 5


def test_api_accepts_an_optional_reviewer_count(monkeypatch):
    """The API accepts an optional reviewer count."""
    app = importlib.import_module("patchwork.app")

    pulls = [(n, "Change", name) for n, name in enumerate(["a", "b", "c", "d", "e"])]
    monkeypatch.setattr(app, "find_pull_requests", lambda repo: pulls)
    assert len(json.loads(app.handle_request("r", "z"))["suggestions"]) == 3
    assert len(json.loads(app.handle_request("r", "z", 4))["suggestions"]) == 4
