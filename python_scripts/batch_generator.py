import pandas as pd
from faker import Faker
import boto3
import os
import random

fake = Faker()
s3_client = boto3.client('s3')
BUCKET_NAME = 'ecommerce-datalake-sank-2026' 

def generate_users(num_users=100):
    users = []
    for _ in range(num_users):
        users.append({
            'user_id': fake.uuid4(),
            'name': fake.name(),
            'email': fake.email(),
            'signup_date': fake.date_between(start_date='-2y', end_date='today').isoformat(),
            'city': fake.city()
        })
    df = pd.DataFrame(users)
    df.to_csv('users.csv', index=False)
    print("Generated users.csv")
    return 'users.csv'

def generate_products(num_products=50):
    categories = ['Electronics', 'Clothing', 'Home', 'Toys', 'Sports']
    products = []
    for _ in range(num_products):
        products.append({
            'product_id': fake.uuid4(),
            'product_name': fake.word().capitalize() + " " + fake.word().capitalize(),
            'category': fake.random_element(categories),
            'price': round(random.uniform(10.0, 500.0), 2)
        })
    df = pd.DataFrame(products)
    df.to_csv('products.csv', index=False)
    print("Generated products.csv")
    return 'products.csv'

def upload_to_s3(file_name, prefix='batch/'):
    s3_client.upload_file(file_name, BUCKET_NAME, f"{prefix}{file_name}")
    print(f"Uploaded {file_name} to s3://{BUCKET_NAME}/{prefix}{file_name}")
    os.remove(file_name) # Clean up local file

if __name__ == "__main__":
    print("Starting Batch Data Generation...")
    user_file = generate_users(100)
    product_file = generate_products(50)
    
    upload_to_s3(user_file)
    upload_to_s3(product_file)
    print("Batch upload complete.")