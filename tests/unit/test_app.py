"""Unit tests for the Flask application."""

import pytest
from app import app


@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index(client):
    """Test the root endpoint returns application info."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert "application" in data
    assert "version" in data


def test_health(client):
    """Test the health endpoint returns 200."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_api_status(client):
    """Test the API status endpoint."""
    response = client.get("/api/status")
    assert response.status_code == 200
    data = response.get_json()
    assert data["api"] == "operational"
