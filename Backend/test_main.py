<<<<<<< HEAD
# pylint: disable=redefined-outer-name
=======
<<<<<<< HEAD
"test_main.py"
#import pytest
from main import app, petData

#@pytest.fixture
def flask_test_client():
    "test client"
=======
>>>>>>> d28dd2c5c6c83b0d33847aa180256c9b50e3abc1
import pytest
from main import app, petData

@pytest.fixture
def client_fixture():
>>>>>>> b2ec2555df7d153571c068152d3db43417d4beff
    with app.test_client() as client:
        yield client

def test_get_pets(client_fixture):
    "test get pets"
    client = client_fixture
    response = client.get('/api/pets/all')
    data = response.get_json()
    assert len(data) == len(petData)

def test_get_pet_by_id(client_fixture):
    "test get pet by id"
    client = client_fixture
    response = client.get('/api/pets/1')
    data = response.get_json()
    assert data[0]['id'] == 1

def test_get_pet_by_invalid_id(client_fixture):
    "test get pet by invalid id"
    client = client_fixture
    response = client.get('/api/pets/999')
    data = response.get_json()
    assert data['error'] == "No pets found with the given ID"

def test_get_pets_by_filter(client_fixture):
    "test get pets by filter"
    client = client_fixture
    response = client.get('/api/pets?name=Fluffy&breed=cat&temperament=2')
    data = response.get_json()
    assert data[0]['name'] == "Fluffy"

def test_get_pets_by_invalid_filter(client_fixture):
    "test get pets by invalid filter"
    client = client_fixture
    response = client.get('/api/pets?name=Fluffy&breed=dog')
    data = response.get_json()
    assert data['error'] == "No pets found under those parameters"

def test_create_pet(client_fixture):
    "test create pet"
    client = client_fixture
    new_pet = {
        "name": "Buddy",
        "breed": "beagle",
        "temperament": 6,
        "picture_url": "url4"
    }
    response = client.post('/api/pets', json=new_pet)
    data = response.get_json()
    assert data['name'] == "Buddy"

def test_create_pet_missing_data(client_fixture):
    "test create pet with missing data"
    client = client_fixture
    new_pet = {
        "name": "Buddy",
        "breed": "beagle",
        "temperament": 6
    }
    response = client.post('/api/pets', json=new_pet)
    data = response.get_json()
    assert data['error'] == 'all areas are required'

def test_delete_pet(client_fixture):
    "test delete pet"
    client = client_fixture
    response = client.delete('/api/pets/1')
    data = response.get_json()
    assert data['message'] == "Pet with ID 1 has been deleted."

def test_delete_pet_not_found(client_fixture):
    "test delete pet not found"
    client = client_fixture
    response = client.delete('/api/pets/999')
    data = response.get_json()
    assert data['error'] == "Pet not found"
