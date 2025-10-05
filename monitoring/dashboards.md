# 📊 CloudWatch Dashboards

1. Navigate to **CloudWatch → Dashboards → Create Dashboard**
2. Add widgets:
   - CPU Utilization (Backend ASG)
   - NetworkIn/Out
   - Memory (if CloudWatch Agent installed)
3. Save as `MERN-App-Dashboard`

You can also automate dashboard creation with:
```bash
aws cloudwatch put-dashboard --dashboard-name MERN-App-Dashboard --dashboard-body file://dashboard.json



---

### `monitoring/logs-setup.py`
```python
"""
logs-setup.py
Sets up CloudWatch Log Group for backend logs.
"""
import boto3

logs = boto3.client('logs')

logs.create_log_group(logGroupName='/mern/backend')
print("Log group created: /mern/backend")

logs.put_retention_policy(
    logGroupName='/mern/backend',
    retentionInDays=14
)
print("Retention policy set to 14 days")

