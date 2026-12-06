#!/bin/bash

# Exit immmediate if any command exits with a non-zero status
set -e

echo "=============================================="
echo "Starting DevSecOps Security Pipeline"
echo "=============================================="

# 1. Code Quality Check (Linting)
echo "[Step 1/3] Running Flake8 for the code quality standards..."
flake8 app/ --max-line-length=100

# 2. Static Application Security Testing (SAST)
echo "[Step 2/3] Running Bandit for Python security vulnerabilities..."
bandit -r app/ -ll

# 3. Custom Python Security Scanner
echo "[Step 3/3] Running Python pattern scanner..."
python scripts/Security_Scanner.py app/

echo "=============================================="
echo "All Security & Quality Checks Passed!"
echo "=============================================="