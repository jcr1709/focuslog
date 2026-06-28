import json
import duckdb
from kafka import KafkaConsumer
from datetime import datetime

con = duckdb.connect('data/focuslog.duckdb')

con.execute("""
    CREATE TABLE IF NOT EXISTS raw_sessions (
        event_id VARCHAR,
        app VARCHAR,
        session_start TIMESTAMP,
        duration_seconds INTEGER,
        device VARCHAR,
        timestamp TIMESTAMP,
        ingested_at TIMESTAMP
    )
""")

consumer = KafkaConsumer(
    'app-sessions',
    bootstrap_servers='localhost:9092',
    value_deserializer=lambda v: json.loads(v.decode('utf-8')),
    auto_offset_reset='latest',
    group_id='focuslog-consumer'
)

print("Consumer started — listening to Kafka...")

for message in consumer:
    session = message.value
    session['ingested_at'] = datetime.now().isoformat()

    con.execute("""
        INSERT INTO raw_sessions VALUES (?, ?, ?, ?, ?, ?, ?)
    """, [
        session['event_id'],
        session['app'],
        session['session_start'],
        session['duration_seconds'],
        session['device'],
        session['timestamp'],
        session['ingested_at']
    ])

    print(f"Saved: {session['app']} | {session['duration_seconds']}s")