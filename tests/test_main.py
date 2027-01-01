from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_item_returns_item():
    response = client.post("/items", json={"name": "Pen", "price": 2.5})

    assert response.status_code == 200
    assert response.json() == {"name": "Pen", "price": 2.5}


def test_create_item_rejects_missing_price():
    response = client.post("/items", json={"name": "Pen"})

    assert response.status_code == 422


def test_create_item_rejects_negative_price():
    response = client.post("/items", json={"name": "Pen", "price": -2.5})

    assert response.status_code == 422


def test_create_item_accepts_free_item():
    response = client.post("/items", json={"name": "Sticker", "price": 0})

    assert response.status_code == 200
    assert response.json() == {"name": "Sticker", "price": 0}
