import os

os.environ.update(MODEL_NAME="test-model", MODEL_LOAD_MB="1", INFERENCE_SECONDS="0")

from app import app  # noqa: E402


def test_health():
    assert app.test_client().get("/health").status_code == 200


def test_detect_requires_file():
    assert app.test_client().post("/detect").status_code == 400
