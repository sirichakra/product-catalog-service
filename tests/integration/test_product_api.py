import uuid
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_create_and_get_product():
    unique_sku = f"TEST-{uuid.uuid4()}"

    payload = {
        "name": "Test Phone",
        "description": "Integration test product",
        "price": 500.0,
        "sku": unique_sku
    }

    response = client.post("/products/", json=payload)
    assert response.status_code == 201

    product = response.json()
    assert product["sku"] == unique_sku

    product_id = product["id"]

    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 200
    assert get_response.json()["sku"] == unique_sku
