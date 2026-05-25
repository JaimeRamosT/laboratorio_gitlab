from fastapi.testclient import TestClient
from hello import app

client = TestClient(app)


def test_greet_default():
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!", "source": "FastAPI"}


def test_greet_with_name():
    response = client.get("/hello?name=UTEC")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, UTEC!", "source": "FastAPI"}


def test_greet_unknown_param_ignored():
    response = client.get("/hello?name=Alice&foo=bar")
    assert response.status_code == 200
    assert response.json()["message"] == "Hello, Alice!"