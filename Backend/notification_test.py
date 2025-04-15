#import sqlite3
import pytest
from notifications import app

@pytest.fixture
def test_notif_adopt(client):
    approved = client.notif_adopt(1)
    denied = client.notif_adopt(0)
    assert approved == '<h1>You have officially adopted {pet_name}</h1>'
    assert denied == '<h1>This pet is currently unavailable for adoption</h1>'
def test_notif_questionnaire(client):
    submitted = client.notif_questionnaire(1)
    not_submitted = client.notif_questionnaire(0)
    assert submitted == '<h1>Your questionnaire has been successfully submitted </h1>' \
    '<h1>and is under review</h1>'
    assert not_submitted == '<h>An issue has been encounter when submitting your questionnaire</h1>'
def test_notif_adopter(client):
    approved = client.notif_adopter(1)
    denied = client.notif_adopter(0)
    assert approved == '<h1>Congratulations! You have been approved to as an adopter</h1>'
    assert denied == '<h1>After careful review,</h1>' \
    '<h1>we cannot approve you as an adopter at this time</h1>'


    