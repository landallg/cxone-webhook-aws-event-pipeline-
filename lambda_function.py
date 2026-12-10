import json
import boto3

sqs = boto3.client('sqs')

def lambda_handler(event, context):

    body = json.loads(event['body'])

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Event received",
            "payload": body
        })
    }
