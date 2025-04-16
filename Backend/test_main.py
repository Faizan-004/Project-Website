# pylint: disable=redefined-outer-name
import pytest
from main import app

@pytest.fixture
def client_fixture():
    with app.test_client() as client:
        yield client

def test_get_pets(client_fixture):
    "Test getting all pets"
    client = client_fixture
    response = client.get('/api/pets/all')
    data = response.get_json()
    assert len(data) > 0

def test_get_pet_by_id(client_fixture):
    "Test getting pet by ID"
    client = client_fixture
    response = client.get('/api/pets/1')
    data = response.get_json()
    assert data['id'] == 1

def test_get_pet_by_invalid_id(client_fixture):
    "Test getting pet by an invalid ID"
    client = client_fixture
    response = client.get('/api/pets/999')
    data = response.get_json()
    assert data['error'] == "Pet not found" 

def test_get_pets_by_filter(client_fixture):
    "Test filtering pets by query parameters"
    client = client_fixture
    response = client.get('/api/pets?name=Fluffy&breed=cat&temperament=2')
    data = response.get_json()
    assert data[0]['name'] == "Fluffy" 

def test_get_pets_by_invalid_filter(client_fixture):
    "Test filtering pets by invalid parameters"
    client = client_fixture
    response = client.get('/api/pets?name=Fluffy&breed=dog') 
    data = response.get_json()
    assert data['error'] == "No pets found under those parameters" 

def test_create_pet(client_fixture):
    "Test creating a new pet"
    client = client_fixture
    new_pet = {
        "name": "Buddy",
        "breed": "beagle",
        "age": 2,
        "temperament": 6,
        "picture_url": "url4"
    }
    response = client.post('/api/pets', json=new_pet)
    data = response.get_json()
    assert data['name'] == "Buddy" 

def test_create_pet_missing_data(client_fixture):
    "Test creating a pet with missing data"
    client = client_fixture
    new_pet = {
        "name": "Buddy",
        "breed": "beagle",
        "temperament": 6
    }  # Missing age and picture_url
    response = client.post('/api/pets', json=new_pet)
    data = response.get_json()
    assert data['error'] == 'All areas are required'

def test_delete_pet(client_fixture):
    "Test deleting a pet"
    client = client_fixture
    response = client.delete('/api/pets/1')
    data = response.get_json()
    assert data['message'] == "Pet with ID 1 has been deleted." 
    
def test_delete_pet_not_found(client_fixture):
    "Test deleting a pet that doesn't exist"
    client = client_fixture
    response = client.delete('/api/pets/999')
    data = response.get_json()
    assert data['error'] == "Pet not found"
