#  End-to-End MERN AWS DevOps Pipeline

##  Overview
This project implements a full CI/CD pipeline for a MERN (MongoDB, Express.js, React.js, Node.js) microservices application using **AWS services, Jenkins, Docker, Boto3, and EKS**.

---

##  Architecture
- **AWS Services**: EC2, ECR, CodeCommit, Auto Scaling, Load Balancer, Route53, CloudWatch, Lambda, SNS, SES, EKS
- **CI/CD**: Jenkins for build and deploy
- **IaC**: Boto3 (Python SDK) for AWS resource provisioning
- **Containerization**: Docker (frontend + backend)
- **Orchestration**: Helm + EKS
- **Monitoring**: CloudWatch
- **Notifications**: ChatOps with SNS, SES, and Slack integration

![Architecture Diagram](docs/architecture-diagram.png)

---

##  Folder Structure
See full structure [here](./).

---

##  Steps

### 1. Setup AWS Environment
- Install AWS CLI & configure with credentials.
- Install Boto3: `pip install boto3`

### 2. Containerize the MERN App
- Build Docker images for frontend/backend
- Push to ECR using `scripts/push_to_ecr.sh`

### 3. CI/CD with Jenkins
- Configure Jenkins using [jenkins/setup-instructions.md](jenkins/setup-instructions.md)
- Build pipeline: `jenkins/Jenkinsfile.build`
- Deploy pipeline: `jenkins/Jenkinsfile.deploy`

### 4. Infrastructure as Code
- Provision infrastructure using `boto3-scripts/`

### 5. Deployment
- Backend via Auto Scaling Group + Load Balancer
- Frontend via EC2 or EKS (Helm charts)

### 6. Monitoring & Notifications
- Set up CloudWatch Alarms & Logs
- Enable SNS + SES for notifications

---

##  Bonus: ChatOps Integration
- Use `chatops/` folder to configure Slack/MS Teams integrations via SNS & Lambda

---

##  Documentation
- [Project Overview](docs/project-overview.md)
- [Prerequisites](docs/prerequisites.md)
- [Workflow](docs/workflow.md)

---

##  Testing
Validate pipeline stages on Jenkins and GitHub:
- Build 
- Test 
- Deploy 

---

##  Submission
Push all files to GitHub repository and submit your repo link on **Vlearn**.

