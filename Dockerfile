FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt /app

RUN apt-get update && \
    apt-get install -y python3-tk

RUN pip install --no-cache-dir -r /app/requirements.txt

COPY . /app/

EXPOSE 2026

WORKDIR /app/app/

CMD ["python", "main.py"]