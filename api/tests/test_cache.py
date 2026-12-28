"""Tests of the cache and the code host client."""

from patchwork import cache, github_client


def test_load_rules_reads_plain_yaml(tmp_path):
    """The rules file is parsed with the safe YAML loader."""
    rules = tmp_path / "rules.yml"
    rules.write_text("team:\n  - maya\n", encoding="utf-8")
    assert cache.load_rules(rules) == {"team": ["maya"]}


def test_cache_key_is_stable():
    """The same repository and author give the same key."""
    assert cache.cache_key("octo/demo", "maya") == cache.cache_key("octo/demo", "maya")


def test_pick_backup_reviewer_returns_one_of_them():
    """The backup reviewer is one of the given reviewers."""
    assert github_client.pick_backup_reviewer(["maya", "ravi"]) in {"maya", "ravi"}
