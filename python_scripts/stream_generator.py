import json
import boto3
import time
from faker import Faker
import random
from datetime import datetime

fake = Faker()
s3_client = boto3.client('s3')
BUCKET_NAME = 'ecommerce-datalake-sank-2026'

# Using dummy IDs for simulation; in a real app, these would map to the batch data
event_types = ['view_item', 'click_item', 'add_to_cart', 'purchase']

def generate_event():
    return {
        'event_id': fake.uuid4(),
        'user_id': fake.uuid4(), # Simulating random user
        'product_id': fake.uuid4(), # Simulating random product
        'event_type': random.choices(event_types, weights=[50, 30, 15, 5])[0], # Weighted probability
        'event_timestamp': datetime.utcnow().isoformat() + 'Z',
        'platform': random.choice(['web', 'mobile_app'])
    }

def stream_data():
    print(f"Starting real-time streaming to s3://{BUCKET_NAME}/streaming/ ... Press Ctrl+C to stop.")
    try:
        while True:
            event = generate_event()
            event_id = event['event_id']
            file_name = f"event_{event_id}.json"
            
            # Put JSON object directly into S3
            s3_client.put_object(
                Bucket=BUCKET_NAME,
                Key=f"streaming/{file_name}",
                Body=json.dumps(event)
            )
            print(f"Streamed: {event['event_type']} at {event['event_timestamp']}")
            
            # Wait a few seconds before the next event to simulate real traffic
            time.sleep(random.uniform(1.0, 3.0)) 
            
    except KeyboardInterrupt:
        print("\nStreaming stopped by user.")

if __name__ == "__main__":
    stream_data()