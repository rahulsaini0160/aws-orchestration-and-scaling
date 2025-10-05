
#!/bin/bash
set -e
# Build both images locally
cd "$(dirname "$0")"/..
docker build -t backend:local -f docker/backend/Dockerfile .
docker build -t frontend:local -f docker/frontend/Dockerfile .
echo "Built backend:local and frontend:local"
