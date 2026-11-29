FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=120 --retries=10 -r requirements.txt

COPY . .
RUN mkdir -p data

EXPOSE 3000

CMD ["python", "app/main.py"]
