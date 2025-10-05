"""
create_asg_backend.py
Creates a launch template, autoscaling group and attaches to target group.
NOTE: Replace AMI, key-name, subnet ids with your values. This is a minimal template.
"""
import boto3
import time

region = 'us-east-1'
ec2 = boto3.client('ec2', region_name=region)
asg = boto3.client('autoscaling', region_name=region)
iam = boto3.client('iam', region_name=region)

def create_launch_template(name='backend-template'):
    resp = ec2.create_launch_template(
        LaunchTemplateName=name,
        LaunchTemplateData={
            'ImageId': 'ami-0c94855ba95c71c99',  # example: change to valid AMI
            'InstanceType': 't3.micro',
            'KeyName': 'my-key',
            'UserData': '#!/bin/bash\nsudo yum update -y\n'
                        'docker run -d -p 3000:3000 my-backend:latest'
        })
    print("Launch template created.")
    return resp['LaunchTemplate']['LaunchTemplateId']

def create_asg(lt_id):
    resp = asg.create_auto_scaling_group(
        AutoScalingGroupName='backend-asg',
        LaunchTemplate={'LaunchTemplateId': lt_id},
        MinSize=1, MaxSize=2, DesiredCapacity=1,
        VPCZoneIdentifier='subnet-xxxxxx'  # replace with actual subnet
    )
    print("ASG created.")
    return resp

if __name__ == "__main__":
    lt = create_launch_template()
    create_asg(lt)
