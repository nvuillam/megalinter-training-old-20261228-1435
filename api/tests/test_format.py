"""Tests of the text helpers."""

from patchwork import format as fmt


def test_slugify_makes_a_short_url_slug():
    """Symbols become dashes and the slug is cut at the maximum length."""
    assert fmt.slugify("Fix: the cache (again)!") == "fix-the-cache-again"
    assert fmt.slugify("a" * 50, max_length=10) == "a" * 10


def test_format_reviewers_joins_names():
    """One name stays alone, several are joined with 'and'."""
    assert fmt.format_reviewers([]) == ""
    assert fmt.format_reviewers(["maya"]) == "maya"
    assert fmt.format_reviewers(["maya", "leo", "sam"]) == "maya, leo and sam"
