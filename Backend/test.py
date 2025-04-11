#import pytest
import sqlite3
from notifications import app
from bookmarks import bookmarks

#@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        clear_test_user()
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
    assert submitted == '<h1>Your questionnaire has been successfully submitted'
    'and is under review</h1>'
    assert not_submitted == '<h>An issue has been encounter when submitting '
    'your questionnaire</h1>'
def test_notif_adopter(client_fixture):
    client = client_fixture
    approved = client.notif_adopter(1)
    denied = client.notif_adopter(0)
    assert approved == '<h1>Congratulations! You have been approved to as an adopter</h1>'
    assert denied == '<h1>After careful review, we cannot approve you as an adopter at this time</h1>'
def test_bookmark_pet(client_fixture):
    client = client_fixture
    new_bookmark = client.bookmark_pet('petid')
    assert 'petid' in bookmarks
    bookmarks.remove('petid')
    assert 'petid' not in bookmarks
