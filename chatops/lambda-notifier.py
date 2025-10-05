"""
lambda-notifier.py
AWS Lambda to publish deployment events to SNS topics (ChatOps notifications).
Trigger: Deployment success/failure events or manual invocation.
"""
import boto3
import os
import json

sns = boto3.client('sns')

def lambda_handler(event, context):
    topic_arn = os.environ.get("SNS_TOPIC_ARN")
    message = {
        "event": event.get("event", "deployment"),
        "status": event.get("status", "success"),
        "details": event.get("details", "No additional details")
    }

    sns.publish(
        TopicArn=topic_arn,
        Message=json.dumps(message),
        Subject=f"Deployment {message['status'].title()}"
    )

    return {
        'statusCode': 200,
        'body': f"Notification sent to {topic_arn}"
    }

