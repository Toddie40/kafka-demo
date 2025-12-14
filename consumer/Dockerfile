FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt

RUN pip install -r requirements.txt

COPY consumer.py /app/consumer.py

ENTRYPOINT ["python", "-u", "consumer.py"]