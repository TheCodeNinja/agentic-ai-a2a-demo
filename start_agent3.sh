#!/bin/bash
cd "$(dirname "$0")"
export PYTHONPATH="$(pwd):$PYTHONPATH"
exec venv/bin/python agents/remote_agent_3/agent.py

