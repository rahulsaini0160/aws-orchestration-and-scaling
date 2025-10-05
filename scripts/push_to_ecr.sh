#!/bin/bash
# Usage: ./push_to_ecr.sh <aws_account_id> <region> <backend_repo> <frontend_repo>
set -e
ACCOUNT=$1
REGION=$2
BACKEND_REPO=$3
FRONTEND_REPO=$4

if [ -z "$ACCOUNT" ]; then
  echo "Usage: $0 <account> <region> <backend_repo> <frontend_repo>"
  exit 1
fi

aws ecr get-login-password --region $REGION | docker login --username AWS --password-stdin ${ACCOUNT}.dkr.ecr.${REGION}.amazonaws.com

docker tag backend:local ${ACCOUNT}.dkr.ecr.${REGION}.amazonaws.com/${BACKEND_REPO}:latest
docker tag frontend:local ${ACCOUNT}.dkr.ecr.${REGION}.amazonaws.com/${FRONTEND_REPO}:latest

docker push ${ACCOUNT}.dkr.ecr.${REGION}.amazonaws.com/${BACKEND_REPO}:latest
docker push ${ACCOUNT}.dkr.ecr.${REGION}.amazonaws.com/${FRONTEND_REPO}:latest

