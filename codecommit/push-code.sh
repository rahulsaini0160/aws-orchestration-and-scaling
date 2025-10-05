#!/bin/bash
# Simple script to push repo to AWS CodeCommit
# Ensure AWS CLI is configured and repo exists: aws codecommit create-repository --repository-name MyRepo
REPO_NAME=$1
REGION=${2:-us-east-1}
if [ -z "$REPO_NAME" ]; then echo "Usage: $0 <CodeCommitRepoName> [region]"; exit 1; fi

git remote add codecommit "https://git-codecommit.${REGION}.amazonaws.com/v1/repos/${REPO_NAME}"
git push codecommit main

