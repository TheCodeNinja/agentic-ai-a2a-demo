#!/bin/bash
# scripts/start_agents.sh

echo "Starting Multi-Agent System..."

# Activate virtual environment
source venv/bin/activate

# Start remote agents in background
echo "Starting Data Processing Agent on port 8001..."
python agents/remote_agent_1/agent.py &
AGENT1_PID=$!

echo "Starting Knowledge Assistant Agent on port 8002..."
python agents/remote_agent_2/agent.py &
AGENT2_PID=$!

# Wait a moment for remote agents to start
sleep 5

# Start coordinator agent
echo "Starting Coordinator Agent on port 8000..."
python agents/coordinator_agent/agent.py &
COORDINATOR_PID=$!

# Start React frontend
echo "Starting React Frontend on port 3000..."
cd frontend && npm start &
FRONTEND_PID=$!

echo "All services started!"
echo "Remote Agent 1 PID: $AGENT1_PID"
echo "Remote Agent 2 PID: $AGENT2_PID"
echo "Coordinator Agent PID: $COORDINATOR_PID"  
echo "Frontend PID: $FRONTEND_PID"

echo "Access the chatbot at: http://localhost:3000"
echo "Press Ctrl+C to stop all services"

# Keep script running
wait

