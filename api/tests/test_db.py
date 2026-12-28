"""Tests of test_db."""

import sqlite3

from patchwork import db


def make_database(path):
    """Create a database with a few pull requests."""
    connection = sqlite3.connect(path)
    connection.execute(
        "CREATE TABLE pull_requests "
        "(id INTEGER, title TEXT, author TEXT, repo TEXT, state TEXT)"
    )
    connection.execute(
        "INSERT INTO pull_requests VALUES (1, 'Fix login', 'maya', 'octo/demo', 'open')"
    )
    connection.execute(
        "INSERT INTO pull_requests VALUES (2, 'Add page', 'tomas', 'octo/site', 'open')"
    )
    connection.commit()
    connection.close()


def test_find_pull_requests_of_a_repository(tmp_path, monkeypatch):
    """Only the open pull requests of the repository are found."""
    database = str(tmp_path / "patchwork.db")
    make_database(database)
    monkeypatch.setattr(db, "DATABASE", database)
    assert db.find_pull_requests("octo/demo") == [(1, "Fix login", "maya")]


def test_repository_name_is_not_run_as_sql(tmp_path, monkeypatch):
    """A repository name is a value, never SQL."""
    database = str(tmp_path / "patchwork.db")
    make_database(database)
    monkeypatch.setattr(db, "DATABASE", database)
    assert db.find_pull_requests("x' OR '1'='1") == []
