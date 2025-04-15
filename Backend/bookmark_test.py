import sqlite3
import pytest
from bookmarks import app, bookmarks

@pytest.fixture
def test_bookmark_pet(client):
    client.bookmark_pet('petid')
    assert 'petid' in bookmarks
    client.bookmarks.remove('petid')
    assert 'petid' not in bookmarks 