import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers = 'localhost:9092',
    value_serializer = lambda v: json.dumps(v).encode('utf-8')
)

APPS = [ 'Instagram', 'YouTube', 'X', 'WhatsApp', 'Reddit', 'LinkedIn']

def generate_session():
    app = random.choices(APPS, weights = [30, 20, 4, 13, 26, 7])[0]

    return {
        'event_id': f'EVT{random.randint(100000, 999999)}',
        'app': app,
        'session_start': datetime.now().isoformat(),
        'duration_seconds': random.randint(30, 1800),
        'device': 'Android',
        'timestamp': datetime.now().isoformat()
    }

print("Producer started — streaming sessions to Kafka...")

while True:
    session = generate_session()
    producer.send('app-sessions', session)
    print(f"Sent: {session['app']} | {session['duration_seconds']}s")
    time.sleep(random.uniform(1, 3))