# 📧 SES Setup Guide

## Step 1: Verify Email Domain / Address
- Go to **AWS SES → Verified Identities**
- Add either:
  - A domain (recommended for orgs)
  - Or a specific email (for testing)

## Step 2: Request Production Access
- SES is sandboxed by default.
- In sandbox, you can only send to verified addresses.
- Submit a request to move out of sandbox via **AWS Support Center**.

## Step 3: Create IAM Role for Lambda
- Permissions needed:
  - `ses:SendEmail`
  - `ses:SendRawEmail`

## Step 4: Test Email Sending
```bash
aws ses send-email \
  --from "noreply@yourdomain.com" \
  --destination "ToAd



---

### `chatops/slack-integration.md`
```markdown
# 💬 Slack ChatOps Integration

## Step 1: Create Slack App
- Go to [https://api.slack.com/apps](https://api.slack.com/apps)
- Click **Create New App**
- Add **Incoming Webhooks** feature

## Step 2: Enable Incoming Webhooks
- Toggle "Activate Incoming Webhooks" = ✅
- Click **Add New Webhook to Workspace**
- Choose a channel (e.g., `#devops-alerts`)
- Copy the **Webhook URL**

## Step 3: AWS SNS → Slack via Lambda
- Modify `chatops/lambda-notifier.py` to post directly:
```python
import requests, os
requests.post(os.environ['SLACK_WEBHOOK_URL'], json={"text": "Deployment Successful!"})


aws lambda update-function-configuration \
  --function-name chatops-notifier \
  --environment "Variables={SLACK_WEBHOOK_URL=https://hooks.slack.com/services/...}"



---

### `chatops/sns-topics.py`
```python
"""
sns-topics.py
Creates SNS topics for ChatOps notifications (deployment success/failure).
"""
import boto3

sns = boto3.client('sns')
topics = ["deployment-success", "deployment-failure"]

def create_topics():
    arns = []
    for t in topics:
        resp = sns.create_topic(Name=t)
        arns.append(resp['TopicArn'])
        print(f"Created topic: {t} ({resp['TopicArn']})")
    return arns

if __name__ == "__main__":
    create_topics()

