import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import pytest
from app import create_app
from app.models import db


@pytest.fixture
def client(tmp_path):
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True
    with app.app_context():
        db.create_all()
    yield app.test_client()

def test_create_and_authenticate(client):
    resp = client.post('/users', json={'name':'Alice','email':'a@x.com','password':'secret123'})
    assert resp.status_code == 201
    assert 'id' in resp.get_json()

    resp = client.post('/login', json={'email':'a@x.com','password':'secret123'})
    assert resp.status_code == 200

def test_login_wrong_password(client):
    client.post('/users', json={'name':'Bob','email':'b@x.com','password':'pass123'})
    resp = client.post('/login', json={'email':'b@x.com','password':'wrong'})
    assert resp.status_code == 401
