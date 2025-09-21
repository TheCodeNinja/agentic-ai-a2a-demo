#!/bin/bash
cd "$(dirname "$0")"
export PYTHONPATH="$(pwd):$PYTHONPATH"
exec venv/bin/python agents/coordinator_agent/agent_distributed.py
