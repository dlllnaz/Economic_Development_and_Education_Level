"""
Task A — Kafka Producer (EEX trade)

Simplified trade message schema:
{
    "trade_id": "<uuid>",
    "market": "<EEX|NordPool|OTC>",
    "product": "<Power Baseload|Power Peak|Gas>",
    "volume_mwh": <float>,
    "price_eur_per_mwh": <float>,
    "timestamp": <unix_ms>
}

Focus: KafkaProducer basics — bootstrap, JSON value serializer, optional key (market),
send and flush/close on shutdown.

Students: implement or experiment with parts marked 
"""
from kafka import KafkaProducer
from kafka.errors import KafkaError, NoBrokersAvailable
import json
import time
import uuid
import random
import os

# Configuration 
TOPIC_NAME = os.environ.get("LAB_TOPIC", "eex-trades")  
KAFKA_BROKERS = os.environ.get("KAFKA_BROKERS", "localhost:9092")
SEND_INTERVAL = float(os.environ.get("LAB_INTERVAL", 1.5))  

# Domain values 
MARKETS = ["EEX", "NordPool", "OTC"]  
PRODUCTS = ["Power Baseload", "Power Peak", "Gas"]  

# Value ranges (students may experiment)
VOLUME_MIN = 0.1
VOLUME_MAX = 500.0
PRICE_MIN = 10.0
PRICE_MAX = 200.0


def create_producer():
    """
    Create and return a KafkaProducer configured with a JSON value serializer.
    TODO: # add key serializer if using keys.
    """
    try:
        
        return producer
    except NoBrokersAvailable as e:
        print(f"Unable to connect to Kafka brokers: {e}")
        raise


def build_trade_message():
    """Create one trade message using the simplified schema."""
    return {
        "trade_id": , # TODO: generate UUID string
        "market": , # TODO: choose random market
        "product": , # TODO: choose random product
        "volume_mwh": round(random.uniform(VOLUME_MIN, VOLUME_MAX), 3),
        "price_eur_per_mwh": round(random.uniform(PRICE_MIN, PRICE_MAX), 2),
        "timestamp": int(time.time() * 1000),
    }


def run_producer(topic=TOPIC_NAME, interval=SEND_INTERVAL):
    """
    Run producer loop
    TODO: Students should:
      - Experiment with keys (partitioning) — currently using market as key.
    """
    producer = create_producer()

    print(f"Producer started. Sending simplified EEX trades to topic '{topic}' every {interval}s")

    try:
        while True:
            # TODO: Create trade message
            msg =
            # TODO: Choose a partition key. 
            key = 
            try:
                #TODO: Send message with optional key
            except KafkaError as e:
                print(f"[ERROR] Failed to send trade {msg['trade_id']}: {e}")
                
            # Compact log line focusing on key producer details
            print(
                f"[SENT] trade_id={} market={} "
                f"product={} volume={} price={}"
            )

            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nStopping producer...")

    finally:
            #TODO: Flush and close producer


if __name__ == "__main__":
    run_producer()