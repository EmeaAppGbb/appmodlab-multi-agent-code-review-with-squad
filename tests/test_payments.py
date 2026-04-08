import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_create_payment():
    # ISSUE: Test without proper setup/teardown
    # ISSUE: No mocking of Stripe API
    # ISSUE: Hardcoded test data
    response = client.post(
        "/api/payments",
        json={
            "merchant_id": 1,
            "amount": 100.00,
            "currency": "USD",
            "customer_email": "test@example.com"
        }
    )
    
    # ISSUE: Incomplete assertions
    assert response.status_code == 200


def test_get_payment():
    # ISSUE: Test depends on database state
    response = client.get("/api/payments/1")
    # ISSUE: No assertion on response content
    assert response.status_code in [200, 404]


# ISSUE: Missing tests for:
# - Error cases
# - Edge cases
# - Security scenarios
# - Concurrent requests
