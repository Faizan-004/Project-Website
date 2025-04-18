# pylint: disable=redefined-outer-name
import pytest
from adoption import app

@pytest.fixture
def client_fixture():
    with app.test_client() as client:
        yield client

def test_create_adoption_success(client_fixture):
    "Test creating a new adoption request"
    client = client_fixture
    response = client.post('/adoptions/', json={
        "user_id": 20,
        "pet_id": 100
    })
    data = response.get_json()
    assert data['approval'] is None

def test_create_adoption_duplicate(client_fixture):
    "Test creating a duplicate adoption request"
    client = client_fixture
    # First creation
    client.post('/adoptions/', json={
        "user_id": 21,
        "pet_id": 101
    })
    # Attempt duplicate
    response = client.post('/adoptions/', json={
        "user_id": 21,
        "pet_id": 101
    })
    data = response.get_json()
    assert data['error'] == 'Adoption request already exists'

def test_create_adoption_missing_fields(client_fixture):
    "Test creating an adoption request with missing fields"
    client = client_fixture
    response = client.post('/adoptions/', json={
        "user_id": 22
        # missing pet_id
    })
    data = response.get_json()
    assert data['error'] == 'user_id and pet_id are required'

def test_update_approval_success(client_fixture):
    "Test successfully updating approval for an adoption"
    client = client_fixture
    # First submit an adoption request
    client.post('/adoptions/', json={
        "user_id": 23,
        "pet_id": 102
    })
    # Then update it
    response = client.put('/adoptions/approve', json={
        "user_id": 23,
        "pet_id": 102,
        "approval": 1
    })
    data = response.get_json()
    assert data['message'] == 'Approval status updated successfully'

def test_update_approval_invalid_value(client_fixture):
    "Test updating approval with an invalid value"
    client = client_fixture
    response = client.put('/adoptions/approve', json={
        "user_id": 23,
        "pet_id": 102,
        "approval": 5  # Invalid value
    })
    data = response.get_json()
    assert data['error'] == 'user_id, pet_id, and valid approval (0 or 1) are required'

def test_update_approval_not_found(client_fixture):
    "Test updating approval for a non-existent record"
    client = client_fixture
    response = client.put('/adoptions/approve', json={
        "user_id": 999,
        "pet_id": 999,
        "approval": 1
    })
    data = response.get_json()
    assert data['error'] == 'Adoption request not found'

def test_get_user_adoptions_found(client_fixture):
    "Test retrieving adoptions by a specific user"
    client = client_fixture
    # Ensure there's at least one request
    client.post('/adoptions/', json={
        "user_id": 24,
        "pet_id": 103
    })
    response = client.get('/adoptions/24')
    data = response.get_json()
    assert response.status_code == 200
    assert data[0]['user_id'] == 24

def test_get_user_adoptions_not_found(client_fixture):
    "Test retrieving adoptions for a user with no requests"
    client = client_fixture
    response = client.get('/adoptions/9999')
    data = response.get_json()
    assert data['error'] == 'No adoptions found for this user'

def test_get_all_adoptions(client_fixture):
    "Test retrieving all adoption requests"
    client = client_fixture
    # Add at least one record to ensure there's data
    client.post('/adoptions/', json={
        "user_id": 25,
        "pet_id": 104
    })
    response = client.get('/adoptions/')
    data = response.get_json()
    assert len(data) > 0
