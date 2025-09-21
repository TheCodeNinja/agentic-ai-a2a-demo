# Distributed Multi-Agent System with A2A Protocol

## Overview

This guide explains how to implement a **distributed multi-agent system** using Google ADK's A2A (Agent-to-Agent) protocol, where agents can run on different servers and communicate over the network.

## Architecture Comparison

### Local Tool-Based System (Current)
```
┌─────────────────────────────────────┐
│           Coordinator Agent         │
│  ┌─────────────────────────────────┐│
│  │    Data Processing Agent        ││  ← Local tools
│  │    Knowledge Assistant Agent    ││  ← Local tools
│  └─────────────────────────────────┘│
└─────────────────────────────────────┘
```

### Distributed A2A System
```
┌─────────────────┐    HTTP/A2A    ┌─────────────────┐
│  Coordinator    │◄──────────────►│ Data Processing │
│  Agent          │                │ Agent           │
│  (Port 8000)    │                │ (Port 8001)     │
└─────────────────┘                └─────────────────┘
         │
         │ HTTP/A2A
         ▼
┌─────────────────┐
│ Knowledge       │
│ Assistant Agent │
│ (Port 8002)     │
└─────────────────┘
```

## Key Components

### 1. Agent Cards (A2A Protocol)

Each agent exposes an **agent card** at a well-known endpoint:

```bash
# Data Processing Agent
GET http://localhost:8001/a2a/data_processing_agent/.well-known/agent-card.json

# Knowledge Assistant Agent  
GET http://localhost:8002/a2a/knowledge_assistant_agent/.well-known/agent-card.json
```

**Agent Card Example:**
```json
{
  "name": "data_processing_agent",
  "description": "Specialized agent for data analysis and processing",
  "version": "1.0.0",
  "capabilities": ["analyze_data", "generate_report"],
  "endpoints": {
    "chat": "/a2a/data_processing_agent/chat",
    "tools": "/a2a/data_processing_agent/tools"
  }
}
```

### 2. Remote Agent Implementation

```python
# agents/remote_agent_1/agent.py
from google.adk.a2a.utils.agent_to_a2a import to_a2a

# Create agent with tools
data_processing_agent = Agent(
    name="data_processing_agent",
    model=deepseek_model,
    tools=[FunctionTool(analyze_data), FunctionTool(generate_report)]
)

# Convert to A2A-compatible server
a2a_app = to_a2a(data_processing_agent, port=8001)

# Run as HTTP server
uvicorn.run(a2a_app, host="127.0.0.1", port=8001)
```

### 3. Coordinator with Remote Agents

```python
# agents/coordinator_agent/agent_distributed.py
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

# Create remote agent connections
data_processing_agent = RemoteA2aAgent(
    name="data_processing_agent",
    description="Agent that handles data analysis and processing tasks",
    agent_card="http://localhost:8001/a2a/data_processing_agent/.well-known/agent-card.json"
)

# Coordinator uses remote agents as sub-agents
coordinator_agent = Agent(
    model=deepseek_model,
    name="coordinator_agent",
    sub_agents=[data_processing_agent, knowledge_assistant_agent]
)
```

## Communication Flow

### 1. User Request
```
User → React Frontend → Coordinator Agent (Port 8000)
```

### 2. Agent Discovery
```
Coordinator → GET /a2a/data_processing_agent/.well-known/agent-card.json
```

### 3. Agent Communication
```
Coordinator → POST /a2a/data_processing_agent/chat
Remote Agent → Process with tools → Return response
Coordinator → Format response → Return to user
```

## Benefits of Distributed A2A

### ✅ **Scalability**
- Agents can run on different servers
- Horizontal scaling by adding more agent instances
- Load balancing across multiple agent servers

### ✅ **Fault Tolerance**
- If one agent fails, others continue working
- Independent deployment and updates
- Service isolation

### ✅ **Microservices Architecture**
- Each agent is an independent service
- Clear service boundaries
- Technology diversity (different languages/frameworks)

### ✅ **Real-time Communication**
- HTTP-based agent-to-agent communication
- Standard REST API protocols
- Easy debugging and monitoring

## Running the Distributed System

### 1. Start All Services
```bash
./scripts/start_distributed.sh
```

### 2. Test the System
```bash
python test_distributed.py
```

### 3. Access the Frontend
```
http://localhost:3000
```

## Production Deployment

### Server 1: Data Processing Agent
```bash
# Deploy to server1.example.com
python agents/remote_agent_1/agent.py
# Runs on port 8001
```

### Server 2: Knowledge Assistant Agent
```bash
# Deploy to server2.example.com  
python agents/remote_agent_2/agent.py
# Runs on port 8002
```

### Server 3: Coordinator Agent
```bash
# Deploy to server3.example.com
python agents/coordinator_agent/agent_distributed.py
# Runs on port 8000
```

### Update Agent Cards
```python
# In coordinator agent
data_processing_agent = RemoteA2aAgent(
    name="data_processing_agent",
    agent_card="http://server1.example.com:8001/a2a/data_processing_agent/.well-known/agent-card.json"
)
```

## Monitoring and Debugging

### Check Agent Health
```bash
curl http://localhost:8001/a2a/data_processing_agent/.well-known/agent-card.json
curl http://localhost:8002/a2a/knowledge_assistant_agent/.well-known/agent-card.json
```

### Monitor Communication
```bash
# Check coordinator health
curl http://localhost:8000/health

# Test chat with A2A agents
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Analyze this data", "user_id": "test", "session_id": "test"}'
```

## Troubleshooting

### Common Issues

1. **Agent Card Not Found (404)**
   - Check if remote agent is running
   - Verify port configuration
   - Check agent name in URL

2. **Connection Refused**
   - Verify network connectivity
   - Check firewall settings
   - Ensure agents are listening on correct ports

3. **A2A Protocol Errors**
   - Check Google ADK version compatibility
   - Verify agent card format
   - Check authentication if required

### Debug Commands
```bash
# Check if agents are running
ps aux | grep "python agents/"

# Check port usage
lsof -i :8001
lsof -i :8002
lsof -i :8000

# Test agent cards
curl -v http://localhost:8001/a2a/data_processing_agent/.well-known/agent-card.json
```

## Conclusion

The distributed A2A system provides:
- **Real agent-to-agent communication** over HTTP
- **Scalable microservices architecture**
- **Production-ready deployment** capabilities
- **Standard REST API protocols** for easy integration

This approach is ideal for production environments where you need agents running on different servers, with proper load balancing, fault tolerance, and independent scaling.

