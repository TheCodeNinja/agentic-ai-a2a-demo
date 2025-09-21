#!/bin/bash
# run_agent.sh - Wrapper script to run agents with virtual environment

# Change to the script directory
cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Execute the command
exec "$@"
