#!/bin/bash
# Deploy backend Auto Scaling Group using Boto3 script
set -e
cd "$(dirname "$0")"/..
python boto3-scripts/create_asg_backend.py
echo "Backend ASG deployed."

