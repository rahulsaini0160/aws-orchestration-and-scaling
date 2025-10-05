# 🔄 Workflow

## Step-by-Step

1. **Developer pushes code** → CodeCommit
2. **Jenkins triggers build**:
   - Builds Docker images
   - Pushes to ECR
3. **IaC scripts** run via Boto3:
   - Creates VPC, ASG, EC2
4. **Frontend** deployed on EC2
5. **Backend** deployed via ASG
6. **EKS** (bonus): Deploy full stack via Helm
7. **Monitoring** via CloudWatch
8. **Notifications** via SNS + Slack (ChatOps)

## Diagram
See `docs/architecture-diagram.png`

