# pylint: disable=redefined-outer-name
import pytest
from notifications import app

@pytest.fixture
def client_fixture():
    with app.test_client() as client:
        yield client

def test_create_notification_missing_params(client_fixture):
    "Test creating a notification with missing required parameters"
    client = client_fixture
    response = client.post('/notifications/')
    data = response.get_json()
    assert data['error'] == 'n_type, user_id, and accept_refuse are required'

def test_create_notification_invalid_type(client_fixture):
    "Test creating a notification with an invalid notification type"
    client = client_fixture
    response = client.post('/notifications/?n_type=invalid&user_id=1&accept_refuse=accept')
    data = response.get_json()
    assert data['error'] == 'Invalid notification type or status'

def test_create_adoption_notification_accept(client_fixture):
    "Test creating a valid adoption notification (accept)"
    client = client_fixture
    route = '/notifications/?n_type=adoption&user_id=1&pet_id=1&accept_refuse=accept'
    response = client.post(route)
    data = response.get_json()
    assert 'officially adopted' in data['notification_message']

def test_create_adoption_notification_refuse(client_fixture):
    "Test creating an adoption notification (refuse)"
    client = client_fixture
    route = '/notifications/?n_type=adoption&user_id=1&pet_id=1&accept_refuse=refuse'
    response = client.post(route)
    data = response.get_json()
    assert data['notification_message'] == 'This pet is currently unavailable for adoption.'

def test_create_questionnaire_notification_accept(client_fixture):
    "Test creating a questionnaire submission notification (accept)"
    client = client_fixture
    response = client.post('/notifications/?n_type=questionnaire&user_id=1&accept_refuse=accept')
    data = response.get_json()
    assert data['notification_message'] == 'Your questionnaire has been successfully submitted.'

def test_create_questionnaire_approval_refuse(client_fixture):
    "Test creating a questionnaire approval notification (refuse)"
    client = client_fixture
    route = '/notifications/?n_type=questionnaire_approval&user_id=1&accept_refuse=refuse'
    response = client.post(route)
    data = response.get_json()
    assert data['notification_message'] == 'We cannot approve you as an adopter at this time.'

def test_get_notifications_existing_user(client_fixture):
    "Test retrieving notifications for a user that has notifications"
    client = client_fixture
    response = client.get('/notifications/1')
    data = response.get_json()
    assert data[0]['user_id'] == 1

def test_get_notifications_no_notifications(client_fixture):
    "Test retrieving notifications for a user with no notifications"
    client = client_fixture
    response = client.get('/notifications/9999')
    data = response.get_json()
    assert data['error'] == 'No notifications found'
