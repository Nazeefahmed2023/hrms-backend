from kafka import KafkaConsumer
import os
import json


BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:9092')


consumer = KafkaConsumer(
'hrms-events',
bootstrap_servers=[BOOTSTRAP],
auto_offset_reset='earliest',
value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)


for msg in consumer:
    print('EVENT:', msg.value)
# process message