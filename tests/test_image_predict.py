import pytest
from fastapi.testclient import TestClient
from app.main import app
import os

client = TestClient(app)

def test_predict_image():
    test_image_path = "test_assets/test_image.jpg"
    assert os.path.exists(test_image_path), "Test image not found"

    with open(test_image_path, "rb") as img:
        files = {"file": ("test_image.jpg", img, "image/jpeg")}
        response = client.post("/predict/image", files=files)

    assert response.status_code == 200
    data = response.json()
    assert "file" in data
    assert "detections" in data
    assert data["type"] == "image/jpeg"
