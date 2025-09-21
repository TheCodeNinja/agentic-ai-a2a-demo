#!/bin/bash

# start_distributed.sh - Start the distributed multi-agent system with A2A protocol

echo "🚀 Starting Distributed Multi-Agent System with A2A Protocol..."
echo "================================================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found. Please copy env.example to .env and configure it."
    exit 1
fi

# Start Remote Agent 1 (Data Processing) on port 8001
echo "Starting Data Processing Agent on port 8001..."
./start_agent1.sh &
AGENT1_PID=$!
echo "Data Processing Agent PID: $AGENT1_PID"

# Start Remote Agent 2 (Knowledge Assistant) on port 8002  
echo "Starting Knowledge Assistant Agent on port 8002..."
./start_agent2.sh &
AGENT2_PID=$!
echo "Knowledge Assistant Agent PID: $AGENT2_PID"

# Wait a bit for remote agents to start
echo "⏳ Waiting for remote agents to initialize..."
sleep 5

# Start Coordinator Agent on port 8000 (distributed version)
echo "Starting Coordinator Agent (Distributed) on port 8000..."
./start_coordinator.sh &
COORDINATOR_PID=$!
echo "Coordinator Agent (Distributed) PID: $COORDINATOR_PID"

# Wait for coordinator to start
sleep 3

# Start React Frontend on port 3000
echo "Starting React Frontend on port 3000..."
cd frontend
npm start &
FRONTEND_PID=$!
echo "Frontend PID: $FRONTEND_PID"
cd ..

echo ""
echo "🎉 All services started!"
echo "================================================================"
echo "📊 Service Status:"
echo "  • Data Processing Agent:    http://localhost:8001"
echo "  • Knowledge Assistant Agent: http://localhost:8002" 
echo "  • Coordinator Agent:        http://localhost:8000"
echo "  • React Frontend:           http://localhost:3000"
echo ""
echo "🌐 Access the chatbot at: http://localhost:3000"
echo ""
echo "🔧 A2A Protocol Features:"
echo "  • Agents communicate via HTTP/JSON"
echo "  • Agent cards available at /.well-known/agent.json"
echo "  • Distributed architecture - agents can run on different servers"
echo "  • Real-time agent-to-agent communication"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for user interrupt
trap 'echo ""; echo "🛑 Stopping all services..."; kill $FRONTEND_PID 2>/dev/null; kill $AGENT1_PID 2>/dev/null; kill $AGENT2_PID 2>/dev/null; kill $COORDINATOR_PID 2>/dev/null; echo "✅ All services stopped."; exit 0' INT

# Keep script running
wait
