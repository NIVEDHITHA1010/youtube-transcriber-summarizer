"""
Tests for youtube-transcriber-summarizer
"""

import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    """Test health endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_transcribe_endpoint_exists():
    """Test transcribe endpoint"""
    response = client.post("/api/v1/transcribe", json={"url": "test"})
    # Tests endpoint availability
    assert response.status_code in [200, 400, 500, 503]

def test_search_endpoint_exists():
    """Test search endpoint"""
    response = client.get("/api/v1/search?q=test")
    # Tests endpoint availability
    assert response.status_code in [200, 400, 500]
