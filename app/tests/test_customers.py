from fastapi.testclient import TestClient
from app.main import app
import pytest
client = TestClient(app)

@pytest.mark.TC001

def test_001_get_existing_customer():

    response = client.get("/customers/101")

    assert response.status_code == 200

    data = response.json()

    assert data["customer_id"] == 101
    assert data["name"] == "John"


@pytest.mark.TC002

def test_002_get_non_existing_customer():

    response = client.get("/customers/999")

    assert response.status_code == 404

    data = response.json()

    assert data["detail"] == "Customer not found"

@pytest.mark.TC003
def test_003_get_customer_invalid_id():

    response = client.get("/customers/abc")

    assert response.status_code == 422


# TC004 — Negative customer ID
@pytest.mark.TC004
def test_004_get_negative_customer_id():
    response = client.get("/customers/-1")

    assert response.status_code in [404, 422]

#POST
# TC005 — Create valid customer
@pytest.mark.TC005
def test_005_create_customer():
    payload = {
        "customer_id": 105,
        "name": "atharva",
        "email": "atharva@gmail.com"
    }

    response = client.post("/customers", json=payload)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.json())

    assert response.status_code == 201
    assert response.json()["name"] == "atharva"
    assert response.json()["email"] == "atharva@gmail.com"

# TC006 — Missing name
@pytest.mark.TC006
def test_006_create_customer_missing_name():
    payload = {
        "email": "test@gmail.com"
    }

    response = client.post("/customers", json=payload)

    assert response.status_code == 422


# TC007 — Missing email
@pytest.mark.TC007
def test_007_create_customer_missing_email():
    payload = {
        "name": "John"
    }

    response = client.post("/customers", json=payload)

    assert response.status_code == 422


# TC008 — Invalid email
@pytest.mark.TC008
def test_008_create_customer_invalid_email():
    payload = {
        "name": "John",
        "email": "invalid-email"
    }

    response = client.post("/customers", json=payload)

    assert response.status_code == 422


# TC009 — Duplicate customer
@pytest.mark.TC009
def test_009_create_duplicate_customer():
    payload = {
        "name": "John",
        "email": "john@gmail.com"
    }

    # First request
    client.post("/customers", json=payload)

    # Duplicate request
    response = client.post("/customers", json=payload)

    assert response.status_code == 422