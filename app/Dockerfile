# Three stages: base (dependencies), test (adds pytest), runtime (what you ship).
# `docker build app` builds the last stage. `--target test` builds the test image.
FROM python:3.12-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
# Copy requirements first: this layer is cached until requirements.txt changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY main.py pytest.ini ./

FROM base AS test
COPY requirements-dev.txt .
RUN pip install --no-cache-dir -r requirements-dev.txt
COPY tests ./tests
CMD ["pytest", "-q"]

FROM base AS runtime
# Run as a non-root user.
USER 10001
EXPOSE 8080
HEALTHCHECK --interval=10s --timeout=3s --retries=5 \
  CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://localhost:8080/health', timeout=2)"]
# One worker with threads: prometheus_client keeps counters per process, so several
# workers would give Prometheus inconsistent numbers (multiprocess mode fixes that).
CMD ["gunicorn", "-b", "0.0.0.0:8080", "-w", "1", "--threads", "4", "main:app"]
