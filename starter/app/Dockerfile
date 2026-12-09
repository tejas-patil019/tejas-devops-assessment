FROM python:3.15.3-alpine3.25

RUN apk update && apk upgrade --no-cache

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip setuptools==84.1.0 wheel \
    && pip install --no-cache-dir -r requirements.txt

COPY app.py .

RUN addgroup -S appgroup \
    && adduser -S appuser -G appgroup \
    && chown -R appuser:appgroup /app

USER appuser

EXPOSE 3000

CMD ["gunicorn", "--workers", "1", "--threads", "4", "--timeout", "60", "--bind", "0.0.0.0:3000", "app:app"]
