import pytest
from fastapi.testclient import TestClient
from app.main import app
import os

client = TestClient(app)

def test_predict_video():
    test_video_path = "test_assets/test_video.mp4"
    assert os.path.exists(test_video_path), "Test video not found"

    with open(test_video_path, "rb") as video:
        files = {"file": ("test_video.mp4", video, "video/mp4")}
        response = client.post("/predict/video", files=files)

    assert response.status_code == 200
    data = response.json()
    assert "file" in data
    assert "detections" in data
    assert data["type"] == "video/mp4"
