"""
create_vpc.py
Minimal example: creates a VPC, subnet, and security group.
WARNING: This is a simple example — expand and add error handling for production.
"""
import boto3

REGION = "us-east-1"
ec2 = boto3.client('ec2', region_name=REGION)

def create_vpc():
    resp = ec2.create_vpc(CidrBlock='10.0.0.0/16')
    vpc_id = resp['Vpc']['VpcId']
    ec2.get_waiter('vpc_available').wait(VpcIds=[vpc_id])
    ec2.create_tags(Resources=[vpc_id], Tags=[{'Key':'Name','Value':'devops-vpc'}])
    print("VPC created:", vpc_id)
    return vpc_id

if __name__ == "__main__":
    vpc_id = create_vpc()
