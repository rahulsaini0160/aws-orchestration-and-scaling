"""
cloudwatch-alarms.py
Creates CloudWatch Alarms for CPU usage on backend ASG instances.
"""
import boto3

cw = boto3.client('cloudwatch')

cw.put_metric_alarm(
    AlarmName='HighCPUBackend',
    MetricName='CPUUtilization',
    Namespace='AWS/EC2',
    Statistic='Average',
    Period=300,
    Threshold=70.0,
    ComparisonOperator='GreaterThanThreshold',
    EvaluationPeriods=2,
    AlarmActions=['arn:aws:sns:us-east-1:123456789012:deployment-failure'],  # replace ARN
    Dimensions=[{'Name': 'AutoScalingGroupName', 'Value': 'backend-asg'}]
)

print("Alarm created: HighCPUBackend")

