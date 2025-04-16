import pytest
from question import app

@pytest.fixture
def client_fixture():
    with app.test_client() as client:
        yield client

def test_submit_valid_questionnaire(client_fixture):
    "Test valid questionnaire submission with auto-approval = Pending"
    client = client_fixture
    response = client.post('/questionnaire/', json={
        'user_id': 1,
        'age': 25,
        'ownedpetbefore': 1,
        'govid': 1,
        'address': '123 Main St'
    })
    data = response.get_json()
    assert response.status_code == 201
    assert data['message'] == 'Questionnaire submitted successfully'

def test_auto_reject_underage(client_fixture):
    "Test auto-rejection for user under 18"
    client = client_fixture
    response = client.post('/questionnaire/', json={
        'user_id': 2,
        'age': 16,
        'ownedpetbefore': 0,
        'govid': 1,
        'address': '456 Street'
    })
    data = response.get_json()
    assert data['approval'] == 0

def test_auto_reject_missing_address(client_fixture):
    "Test auto-rejection for missing address"
    client = client_fixture
    response = client.post('/questionnaire/', json={
        'user_id': 3,
        'age': 30,
        'ownedpetbefore': 1,
        'govid': 1,
        'address': ''
    })
    data = response.get_json()
    assert data['approval'] == 0

def test_reject_duplicate_submission(client_fixture):
    "Test rejecting duplicate questionnaire submission"
    client = client_fixture
    client.post('/questionnaire/', json={
        'user_id': 4,
        'age': 22,
        'ownedpetbefore': 0,
        'govid': 1,
        'address': '789 Street'
    })
    response = client.post('/questionnaire/', json={
        'user_id': 4,
        'age': 22,
        'ownedpetbefore': 0,
        'govid': 1,
        'address': '789 Street'
    })
    data = response.get_json()
    assert data['error'] == 'Questionnaire already submitted for this user'

def test_update_approval_success(client_fixture):
    "Test updating approval value"
    client = client_fixture
    # Submit fresh questionnaire
    client.post('/questionnaire/', json={
        'user_id': 5,
        'age': 19,
        'ownedpetbefore': 0,
        'govid': 1,
        'address': '999 Ave'
    })
    # Approve it
    response = client.put('/questionnaire/5', json={'approval': 1})
    data = response.get_json()
    assert data['message'] == 'Approval status updated successfully'

def test_update_approval_invalid(client_fixture):
    "Test updating approval with invalid value"
    client = client_fixture
    response = client.put('/questionnaire/5', json={'approval': 3})
    data = response.get_json()
    assert data['error'] == 'Approval must be 0 (rejected) or 1 (approved)'

def test_update_approval_not_found(client_fixture):
    "Test updating approval for non-existent user"
    client = client_fixture
    response = client.put('/questionnaire/999', json={'approval': 1})
    data = response.get_json()
    assert data['error'] == 'Questionnaire not found'

def test_get_all_questionnaires(client_fixture):
    "Test retrieving all questionnaire records"
    client = client_fixture
    response = client.get('/questionnaire/')
    data = response.get_json()
    assert len(data) > 0

def test_get_pending_questionnaires(client_fixture):
    "Test retrieving questionnaires with approval = NULL"
    client = client_fixture
    # Submit new pending questionnaire
    client.post('/questionnaire/', json={
        'user_id': 6,
        'age': 26,
        'ownedpetbefore': 1,
        'govid': 1,
        'address': 'Somewhere'
    })
    response = client.get('/questionnaire/pending')
    data = response.get_json()
    assert any(entry['approval'] is None for entry in data)
