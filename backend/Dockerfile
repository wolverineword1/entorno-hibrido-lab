# Puedes cambiar esta línea por node:20-slim, php:8.2-apache, golang:1.21, etc.
FROM python:3.11-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir flask psycopg2-binary

# Puerto estándar para Render y la mayoría de nubes
EXPOSE 10000

CMD ["python", "app.py"]
