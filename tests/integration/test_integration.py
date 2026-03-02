"""Integration tests for API endpoints."""

import os
import requests
import pytest


BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")


@pytest.mark.skipif(
    os.environ.get("BASE_URL") is None,
    reason="BASE_URL not set - skipping integration tests"
)
def test_api_status():
    """Verify the API status endpoint returns operational status."""
    response = requests.get(f"{BASE_URL}/api/status", timeout=10)
    assert response.status_code == 200
    data = response.json()
    assert data["api"] == "operational"
    assert "version" in data
