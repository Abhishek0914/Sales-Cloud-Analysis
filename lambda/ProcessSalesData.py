import json
import boto3
import uuid
from datetime import datetime

# AWS Clients
s3 = boto3.client('s3')
sns = boto3.client('sns')
dynamodb = boto3.resource('dynamodb')

# Replace with your actual table name
TABLE_NAME = "SalesData"  
# Replace with your full SNS Topic ARN
SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:TOPIC-NAME" 

def lambda_handler(event, context):
    try:
        # Get bucket & object key from S3 event
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        
        # Read JSON file from S3
        file_obj = s3.get_object(Bucket=bucket, Key=key)
        sale = json.loads(file_obj['Body'].read())

        # Store in DynamoDB
        table = dynamodb.Table(TABLE_NAME)
        #table.put_item(Item=sale)
        response = table.put_item(Item=sale)
        print(f"DynamoDB put_item response: {response}")

        # Check for anomalies
        if sale.get('price', 0) > 1500 or sale.get('quantity', 0) > 3:
            message = f"Anomaly detected: {sale}"
            sns.publish(
                TopicArn=SNS_TOPIC_ARN,
                Message=message,
                Subject="Sales Anomaly Alert"
            )

        return {"statusCode": 200, "body": f"Processed sale: {sale['sale_id']}"}

    except Exception as e:
        print(f"Error processing file {key} from bucket {bucket}: {e}")
        return {"statusCode": 500, "body": str(e)}
