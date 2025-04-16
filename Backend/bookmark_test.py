# pylint: disable=redefined-outer-name
import pytest
from bookmarks import app

@pytest.fixture
def client_fixture():
    with app.test_client() as client:
        yield client

def test_add_bookmark(client_fixture):
    "Test adding a bookmark"
    client = client_fixture
    new_bookmark = {
        "user_id": 1,
        "pet_id": 2
    }
    response = client.post('/bookmarks/', json=new_bookmark)
    data = response.get_json()
    assert data['message'] == 'Bookmark added'

def test_add_bookmark_missing_data(client_fixture):
    "Test adding a bookmark with missing user_id or pet_id"
    client = client_fixture
    new_bookmark = {
        "user_id": 1
    }  # Missing pet_id
    response = client.post('/bookmarks/', json=new_bookmark)
    data = response.get_json()
    assert data['error'] == 'user_id and pet_id are required'

def test_get_user_bookmarks(client_fixture):
    "Test retrieving bookmarks for a user"
    client = client_fixture
    # First, add a bookmark
    client.post('/bookmarks/', json={"user_id": 1, "pet_id": 2})
    response = client.get('/bookmarks/1')
    data = response.get_json()
    assert len(data) > 0

def test_get_user_bookmarks_no_bookmarks(client_fixture):
    "Test retrieving bookmarks for a user with no bookmarks"
    client = client_fixture
    response = client.get('/bookmarks/999')  # Assuming user 999 has no bookmarks
    data = response.get_json()
    assert data['error'] == 'No bookmarks found for user'

def test_delete_bookmark(client_fixture):
    "Test deleting a bookmark"
    client = client_fixture
    # First, add a bookmark to be deleted
    client.post('/bookmarks/', json={"user_id": 1, "pet_id": 2})
    
    # Now, delete the bookmark
    response = client.delete('/bookmarks/', json={"user_id": 1, "pet_id": 2})
    data = response.get_json()
    assert data['message'] == 'Bookmark deleted successfully'

def test_delete_bookmark_not_found(client_fixture):
    "Test deleting a bookmark that doesn't exist"
    client = client_fixture
    # Try deleting a bookmark that doesn't exist
    response = client.delete('/bookmarks/', json={"user_id": 1, "pet_id": 999})
    data = response.get_json()
    assert data['error'] == 'Bookmark not found'

def test_delete_bookmark_missing_data(client_fixture):
    "Test deleting a bookmark with missing user_id or pet_id"
    client = client_fixture
    # Missing pet_id
    response = client.delete('/bookmarks/', json={"user_id": 1})
    data = response.get_json()
    assert data['error'] == 'user_id and pet_id are required'
