FROM python:3.9

WORKDIR /app

ENV API_TOKEN=docscan-local-token-not-real

COPY . .

RUN apt-get update && apt-get install -y curl vim net-tools
RUN pip install -r requirements.txt

EXPOSE 5000

CMD gunicorn --workers 1 --threads 4 --timeout 60 -b 0.0.0.0:8734 app:app
