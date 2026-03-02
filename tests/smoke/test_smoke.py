"""Smoke tests run against a deployed environment."""

import os
import requests
import pytest


BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")


@pytest.mark.skipif(
    os.environ.get("BASE_URL") is None,
    reason="BASE_URL not set - skipping smoke tests"
)
def test_health_endpoint():
    """Verify the health endpoint is accessible."""
    response = requests.get(f"{BASE_URL}/health", timeout=10)
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


@pytest.mark.skipif(
    os.environ.get("BASE_URL") is None,
    reason="BASE_URL not set - skipping smoke tests"
)
def test_root_endpoint():
    """Verify the root endpoint responds."""
    response = requests.get(f"{BASE_URL}/", timeout=10)
    assert response.status_code == 200
