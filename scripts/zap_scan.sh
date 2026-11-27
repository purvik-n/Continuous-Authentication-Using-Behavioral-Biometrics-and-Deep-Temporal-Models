#!/usr/bin/env bash
# ==============================================================================
# TrustLoop - OWASP ZAP Baseline Security Scan (Linux/macOS Docker Runner)
# ==============================================================================
# Runs the official OWASP ZAP baseline scan container against the backend.
# Outputs are stored in docs/security/ as zap_report.html and zap_report.json.
# ==============================================================================

set -euo pipefail

echo "[TrustLoop Security Scan] Checking backend connectivity on port 8000..."
if ! curl -s --head --request GET http://127.0.0.1:8000/docs | grep -q "200 OK"; then
    echo "[WARNING] Backend is not currently reachable on http://127.0.0.1:8000!"
    echo "Please launch TrustLoop first: python3 start.py"
    exit 1
fi

echo "[TrustLoop Security Scan] Ensuring docs/security directory exists..."
mkdir -p docs/security

echo "[TrustLoop Security Scan] Pulling OWASP ZAP Docker image (zaproxy/zap-stable)..."
docker pull zaproxy/zap-stable:latest

echo "[TrustLoop Security Scan] Running OWASP ZAP Baseline Scan..."
# Use host.docker.internal on macOS/Windows, or --network="host" with localhost on Linux
TARGET_URL="http://host.docker.internal:8000"
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    TARGET_URL="http://localhost:8000"
    docker run --rm --network="host" \
        -v "$(pwd)/docs/security:/zap/wrk/:rw" \
        zaproxy/zap-stable zap-baseline.py \
        -t "$TARGET_URL" \
        -g gen.conf \
        -r zap_report.html \
        -J zap_report.json \
        -I || true
else
    docker run --rm \
        -v "$(pwd)/docs/security:/zap/wrk/:rw" \
        zaproxy/zap-stable zap-baseline.py \
        -t "$TARGET_URL" \
        -g gen.conf \
        -r zap_report.html \
        -J zap_report.json \
        -I || true
fi

echo ""
echo "[TrustLoop Security Scan] Scan complete! Reports available at:"
echo "  - docs/security/zap_report.html"
echo "  - docs/security/zap_report.json"
