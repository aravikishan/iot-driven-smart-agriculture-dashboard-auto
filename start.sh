#!/bin/bash
set -e
echo "Starting IoT-Driven Smart Agriculture Dashboard..."
uvicorn app:app --host 0.0.0.0 --port 9079 --workers 1
