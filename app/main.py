"""Small Flask service used to practise DevOps topics.

Endpoints
  /          greeting from the ConfigMap/env (GREETING)
  /health    liveness/readiness probe target
  /version   APP_VERSION from the environment
  /metrics   Prometheus metrics
  /slow      sleeps for ?seconds=N (max 10), to trigger latency alerts
  /fail      always returns 500, to trigger error-rate alerts
"""
import os
import time

from flask import Flask, g, jsonify, request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

app = Flask(__name__)

REQUESTS = Counter("app_requests_total", "Total HTTP requests", ["path", "status"])
LATENCY = Histogram("app_request_seconds", "Request latency in seconds", ["path"])


def version() -> str:
    return os.getenv("APP_VERSION", "1.0.0")


def greeting() -> str:
    return os.getenv("GREETING", "Hello from the Python DevOps lab")


@app.before_request
def start_timer():
    g.start = time.perf_counter()


@app.after_request
def record_metrics(response):
    path = request.url_rule.rule if request.url_rule else "unmatched"
    LATENCY.labels(path).observe(time.perf_counter() - g.start)
    REQUESTS.labels(path, response.status_code).inc()
    return response


@app.get("/")
def index():
    return jsonify(message=greeting())


@app.get("/health")
def health():
    return jsonify(status="UP")


@app.get("/version")
def get_version():
    return jsonify(version=version())


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)


@app.get("/slow")
def slow():
    seconds = min(float(request.args.get("seconds", "1")), 10.0)
    time.sleep(seconds)
    return jsonify(slept=seconds)


@app.get("/fail")
def fail():
    return jsonify(error="forced failure"), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
