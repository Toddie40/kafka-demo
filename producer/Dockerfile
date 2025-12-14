FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app/requirements.txt

RUN pip install -r requirements.txt

COPY producer.py /app/producer.py

CMD ["python", "-u", "producer.py"]