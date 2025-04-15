import pytest
import sqlite3
from bookmarks import app, bookmarks

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        clear_test_user()
        yield client
def test_bookmark_pet(client):
    new_bookmark = client.bookmark_pet('petid'):
    assert 'petid' in bookmarks
    bookmarks.remove('petid')
    assert 'petid' not in bookmarks 