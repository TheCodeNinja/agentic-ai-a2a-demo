#!/bin/bash  
# scripts/stop_agents.sh

echo "Stopping Multi-Agent System..."

# Kill processes on specific ports
lsof -ti:8000 | xargs kill -9 2>/dev/null
lsof -ti:8001 | xargs kill -9 2>/dev/null  
lsof -ti:8002 | xargs kill -9 2>/dev/null
lsof -ti:3000 | xargs kill -9 2>/dev/null

echo "All services stopped!"

