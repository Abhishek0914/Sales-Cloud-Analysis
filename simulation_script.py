import json
import time
import boto3
from datetime import datetime
import random
import uuid

s3 = boto3.client('s3')

BUCKET_NAME = "realtime-sales-data"

products = ["Laptop", "Phone", "Tablet", "Headphones", "Monitor"]

def generate_sale():
    return {
        "sale_id": str(uuid.uuid4()),
        "timestamp": datetime.utcnow().isoformat(),
        "product": random.choice(products),
        "quantity": random.randint(1, 5),
        "price": round(random.uniform(100, 2000))
    }

while True:
    sale = generate_sale()
    filename = f"sale_{int(time.time())}.json"
    with open(filename, "w") as f:
        json.dump(sale, f)
    
    s3.upload_file(filename, BUCKET_NAME, filename)
    print(f"Uploaded: {sale}")
    time.sleep(5)  # Wait 5 seconds before next sale
