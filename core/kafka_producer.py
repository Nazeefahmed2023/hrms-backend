from kafka import KafkaProducer
import json
from django.conf import settings

BOOTSTRAP = settings.KAFKA_BOOTSTRAP

producer = None   # <--- TEMP FIX

def get_producer():
    global producer
    if producer is None:
        producer = KafkaProducer(
            bootstrap_servers=[BOOTSTRAP],
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            retries=3
        )
    return producer

def send_event(event):
    p = get_producer()
    p.send('my_topic', event)
