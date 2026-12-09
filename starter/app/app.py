import io
import os
import time

from flask import Flask, Response, jsonify, request
from PIL import Image

app = Flask(__name__)

MODEL_NAME = os.environ["MODEL_NAME"]
MODEL_LOAD_MB = int(os.getenv("MODEL_LOAD_MB", "150"))
INFERENCE_SECONDS = float(os.getenv("INFERENCE_SECONDS", "8"))

# Stand-in for model weights.
_weights = bytearray(b"\x01") * (MODEL_LOAD_MB * 1024 * 1024)
_stats = {"requests": 0, "errors": 0, "seconds": 0.0}


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/ready")
def ready():
    return jsonify(status="ready", model=MODEL_NAME)


@app.get("/version")
def version():
    return jsonify(release=os.getenv("RELEASE_ID", "unset"), model=MODEL_NAME)


@app.get("/metrics")
def metrics():
    body = (
        "# TYPE docscan_requests_total counter\n"
        f"docscan_requests_total {_stats['requests']}\n"
        "# TYPE docscan_errors_total counter\n"
        f"docscan_errors_total {_stats['errors']}\n"
        "# TYPE docscan_inference_seconds_sum counter\n"
        f"docscan_inference_seconds_sum {_stats['seconds']}\n"
    )
    return Response(body, mimetype="text/plain")


@app.post("/detect")
def detect():
    _stats["requests"] += 1
    upload = request.files.get("file")
    if upload is None:
        _stats["errors"] += 1
        return jsonify(error="form field 'file' is required"), 400

    data = upload.read()
    try:
        size = Image.open(io.BytesIO(data)).size
    except OSError:
        size = None

    time.sleep(INFERENCE_SECONDS)
    _stats["seconds"] += INFERENCE_SECONDS
    return jsonify(model=MODEL_NAME, bytes=len(data), image_size=size, detections=[])
