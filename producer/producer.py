from kafka import KafkaProducer
import os
from socket import gethostname
from time import sleep, time

# Read env vars for config
topic = os.getenv('KAFKA_TOPIC', 'fallback_topic')
kafka_server = os.getenv('KAFKA_SERVER_NAME', 'kafka')
kafka_port = os.getenv('KAFKA_PORT', '9092')
interval = 5 # seconds
client_id = gethostname()

# initialise thew consumer

for attempt in range(5):
    try:
        producer = KafkaProducer(
                    bootstrap_servers=f'{kafka_server}:{kafka_port}',
                    client_id=client_id
                    )
        break
    except Exception as e:
        print(f"Failed connection attempt {attempt}. Unable to initialise connection to kafka server. {e}")
        print(f"Trying again in {interval} seconds...")
        sleep(interval)

# Push events to the event stream
print("Generating events for events...")
while True:
    
    try:
        event_value = f"New event. Sent at {time()}!"
        print(f"pushing event: {event_value}...")
        # push event
        producer.send(
            topic,
            key=client_id.encode('utf-8'),
            value=event_value.encode('utf-8')
        )

    except Exception as e:
        print(f"Unable to connect to {kafka_server}, will try again in {interval} seconds.\nError: {e}")

    # sleeeeeep now zzz
    sleep(interval)
