# 🧩 Jenkins Setup Instructions

1. **Install Plugins**
   - Docker
   - AWS Credentials
   - Pipeline
   - Git
   - CloudWatch (optional)

2. **Add Credentials**
   - AWS Access Keys → ID: `aws-creds`
   - GitHub token (optional)

3. **Create Jobs**
   - `MERN-Build` → uses `jenkins/Jenkinsfile.build`
   - `MERN-Deploy` → uses `jenkins/Jenkinsfile.deploy`

4. **Configure Trigger**
   - Poll SCM (every 5 mins) or Webhook from CodeCommit

5. **Verify**
   - Check Jenkins logs
   - Verify build in ECR

