#!/bin/bash

echo "=============================="
echo "Building Extension"
echo "=============================="
bash scripts/build.sh

echo ""
echo "=============================="
echo "Running Verification"
echo "=============================="
python test_verification.py
