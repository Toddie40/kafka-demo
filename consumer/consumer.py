from kafka import KafkaConsumer
import os
from socket import gethostname
from time import sleep

# Read env vars for config
topic = os.getenv('KAFKA_TOPIC', 'fallback_topic')
kafka_server = os.getenv('KAFKA_SERVER_NAME', 'kafka')
kafka_port = os.getenv('KAFKA_PORT', '9092')
interval = 5 # seconds
client_id = gethostname()

# initialise thew consumer

for attempt in range(5):
    try:
        consumer = KafkaConsumer(
                    topic,
                    bootstrap_servers=f'{kafka_server}:{kafka_port}',
                    client_id=client_id,
                    group_id='test-consumer-group',
                    auto_offset_reset='earliest'
                    )
        break
    except Exception as e:
        print(f"Failed connection attempt {attempt}. Unable to initialise connection to kafka server. {e}")
        print(f"Trying again in {interval} seconds...")
        sleep(interval)

# listen for events and output to console
print("Listening for events...")
while True:
    
    try:
        # listnen
        result_dict = consumer.poll(timeout_ms=1000)

        # print
        if result_dict:
            for topic_partition, messages in result_dict.items():
                for message in messages:
                    print(f"Received: {message.value.decode('utf-8')}")
        else:
            print("No messages received")
    
    except Exception as e:
        print(f"Unable to connect to {kafka_server}, will try again in {interval} seconds.")

    # sleeeeeep now zzz
    sleep(interval)
