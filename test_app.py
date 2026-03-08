from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_members():
    client = app.test_client()
    response = client.get("/members")
    assert response.status_code == 200

def test_classes():
    client = app.test_client()
    response = client.get("/classes")
    assert response.status_code == 200