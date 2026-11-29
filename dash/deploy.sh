#!/usr/bin/env bash
# Build the page and apply it to homek8s. Run from anywhere, after editing src/.
set -euo pipefail
cd "$(dirname "$0")"
npm ci --no-audit --no-fund --silent
npm run build --silent
kubectl apply -k .
kubectl -n dash rollout status deploy/dash --timeout=90s
