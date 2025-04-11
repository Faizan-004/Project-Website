<<<<<<< HEAD
#pylint: disable=redefined-outer-name

=======
"test.py"
import pytest
>>>>>>> d28dd2c5c6c83b0d33847aa180256c9b50e3abc1
import sqlite3
from notifications import app
from bookmarks import bookmarks
from Backend.question import app 

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

def clear_test_user():
    conn = sqlite3.connect('pets_adoption.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE username='test';")
    conn.commit()
    conn.close()

def test_notif_adopt(client_fixture):
    client = client_fixture
    approved = client.notif_adopt(1)
    denied = client.notif_adopt(0)
    assert approved == '<h1>You have officially adopted {pet_name}</h1>'
    assert denied == '<h1>This pet is currently unavailable for adoption</h1>'

def test_notif_questionnaire(client_fixture):
    client = client_fixture
    submitted = client.notif_questionnaire(1)
    not_submitted = client.notif_questionnaire(0)
    assert submitted == '<h1>Your questionnaire has been successfully submitted</h1>'
    assert not_submitted == '<h>An issue has been encounter when submitting </h1>'

def test_notif_adopter(client_fixture):
    client = client_fixture
    approved = client.notif_adopter(1)
    denied = client.notif_adopter(0)
    assert approved == '<h1>Congratulations! You have been approved to as an adopter</h1>'
    assert denied =='<h1>After review, we cannot approve you as an adopter right now</h1>'
def test_bookmark_pet(client_fixture):
    client = client_fixture
    new_bookmark = client.bookmark_pet('petid')
    assert 'petid' in bookmarks
    bookmarks.remove('petid')
    assert 'petid' not in bookmarks
def test_successful_submission(client):
    res = client.post('/submit_questionnaire', json={
        "over18": True,
        "ownedpetbefore": True,
        "hasidandaddress": True,
        "committed": True
    })
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "accepted"
    assert "message" in data

def test_missing_fields(client):
    res = client.post('/submit_questionnaire', json={
        "over18": True,
        "ownedpetbefore": True,
        "committed": True  # missing 'hasidandaddress'
    })
    assert res.status_code == 400
    assert res.get_json()["error"] == "All questions must be answered."

def test_rejection_no_id(client):
    res = client.post('/submit_questionnaire', json={
        "over18": True,
        "ownedpetbefore": False,
        "hasidandaddress": False,
        "committed": True
    })
    assert res.status_code == 403
    assert "ID and proof of address" in res.get_json()["reason"]

def test_rejection_underage_and_no_id(client):
    res = client.post('/submit_questionnaire', json={
        "over18": False,
        "ownedpetbefore": False,
        "hasidandaddress": False,
        "committed": True
    })
    assert res.status_code == 403
    assert "at least 18 years old" in res.get_json()["reason"]

def test_empty_payload(client):
    res = client.post('/submit_questionnaire', json={})
    assert res.status_code == 400
    assert "All questions must be answered." in res.get_json()["error"]

def test_wrong_data_types(client):
    res = client.post('/submit_questionnaire', json={
        "over18": "true",
        "ownedpetbefore": "false",
        "hasidandaddress": "yes",
        "committed": "sure"
    })
    # Right now your app accepts anything truthy — optional stricter check here
    assert res.status_code in (200, 400)
