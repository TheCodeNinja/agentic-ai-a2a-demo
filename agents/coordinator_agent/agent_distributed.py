# agents/coordinator_agent/agent_distributed.py
import os
import asyncio
import httpx
from typing import Dict, Any, List, Optional
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent, AGENT_CARD_WELL_KNOWN_PATH
from google.adk.sessions import InMemorySessionService, Session
from google.adk.runners import Runner
from google.genai import types
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# Configure DeepSeek model
deepseek_model = LiteLlm(
    model="deepseek/deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    api_base=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
)

# Agent status tracking with caching
agent_statuses = {
    "data_processing": "unknown",
    "knowledge_assistant": "unknown", 
    "supporters": "unknown"
}

# Cache for agent status to reduce HTTP calls
agent_status_cache = {
    "last_updated": 0,
    "cache_duration": 30,  # Cache for 30 seconds
    "statuses": agent_statuses.copy()
}

# HTTP client with connection pooling for better performance
http_client = httpx.AsyncClient(
    timeout=httpx.Timeout(1.5),
    limits=httpx.Limits(max_keepalive_connections=10, max_connections=20)
)

async def check_agent_status(agent_name: str, port: int) -> str:
    """Check if a remote agent is online with optimized timeout and connection pooling"""
    try:
        # Use pooled HTTP client for better performance
        response = await http_client.get(f"http://localhost:{port}/.well-known/agent.json")
        if response.status_code == 200:
            return "online"
        else:
            return "offline"
    except Exception as e:
        print(f"Health check failed for {agent_name}: {e}")
        return "offline"

async def update_agent_statuses():
    """Update the status of all remote agents in parallel"""
    global agent_statuses, agent_status_cache
    
    # Check if cache is still valid
    import time
    current_time = time.time()
    if (current_time - agent_status_cache["last_updated"]) < agent_status_cache["cache_duration"]:
        # Use cached statuses
        agent_statuses.update(agent_status_cache["statuses"])
        return
    
    remote_agents = [
        ("data_processing", int(os.getenv("REMOTE_AGENT_1_PORT", 8001))),
        ("knowledge_assistant", int(os.getenv("REMOTE_AGENT_2_PORT", 8002))),
        ("supporters", int(os.getenv("REMOTE_AGENT_3_PORT", 8003)))
    ]
    
    # Check all agents in parallel for better performance
    tasks = [check_agent_status(agent_name, port) for agent_name, port in remote_agents]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    
    # Update statuses
    for i, (agent_name, port) in enumerate(remote_agents):
        if isinstance(results[i], Exception):
            agent_statuses[agent_name] = "offline"
        else:
            agent_statuses[agent_name] = results[i]
    
    # Update cache
    agent_status_cache["last_updated"] = current_time
    agent_status_cache["statuses"] = agent_statuses.copy()

async def get_agent_status_info() -> str:
    """Get current agent status information for the coordinator"""
    await update_agent_statuses()
    
    status_info = []
    for agent_name, status in agent_statuses.items():
        if status == "offline":
            status_info.append(f"- {agent_name.replace('_', ' ').title()} Agent: ❌ OFFLINE (Cannot route to this agent)")
        else:
            status_info.append(f"- {agent_name.replace('_', ' ').title()} Agent: ✅ ONLINE (Available for routing)")
    
    return "\n".join(status_info)

def get_agent_availability_status() -> Dict[str, str]:
    """Get current status of all agents"""
    return {
        "data_processing": agent_statuses.get("data_processing", "unknown"),
        "knowledge_assistant": agent_statuses.get("knowledge_assistant", "unknown"),
        "supporters": agent_statuses.get("supporters", "unknown")
    }

# Create remote agent connections using A2A protocol
# These agents are running on different servers/ports
data_processing_agent = RemoteA2aAgent(
    name="data_processing_agent",
    description="Agent that handles data analysis and processing tasks",
    agent_card=(
        f"http://localhost:{os.getenv('REMOTE_AGENT_1_PORT', 8001)}/.well-known/agent.json"
    )
)

knowledge_assistant_agent = RemoteA2aAgent(
    name="knowledge_assistant_agent", 
    description="Agent that provides knowledge assistance and research",
    agent_card=(
        f"http://localhost:{os.getenv('REMOTE_AGENT_2_PORT', 8002)}/.well-known/agent.json"
    )
)

supporters_agent = RemoteA2aAgent(
    name="supporters_agent",
    description="Agent that manages supporter information, analytics, and engagement",
    agent_card=(
        f"http://localhost:{os.getenv('REMOTE_AGENT_3_PORT', 8003)}/.well-known/agent.json"
    )
)

# Create the coordinator agent with remote A2A agents as sub-agents
coordinator_agent = Agent(
    model=deepseek_model,
    name="coordinator_agent",
    description="Main coordinator agent that orchestrates tasks between specialized agents",
    instruction="""You are the coordinator agent responsible for routing user requests to the appropriate specialized agents.

Available agents:
1. data_processing_agent: Handles data analysis, processing, and report generation
2. knowledge_assistant_agent: Provides knowledge retrieval, research, and educational assistance
3. supporters_agent: Manages supporter information, analytics, and engagement

Current agent status:
{agent_status}

IMPORTANT: Before attempting to route any request, you MUST check the agent status above. 
- If an agent is OFFLINE, you cannot route to it
- If an agent is ONLINE, you can route to it
- You can only help users when the required specialized agents are available

When a user makes a request:
1. First, check which agent(s) would normally handle this request
2. Check if those agent(s) are ONLINE in the status above
3. If the required agent is OFFLINE, inform the user that the agent is currently unavailable
4. If the required agent is ONLINE, proceed with routing to that agent
5. Be transparent about agent availability and your limitations as a coordinator

Remember: You are a coordinator, not a knowledge provider. You can only help when specialized agents are available.""",
    sub_agents=[data_processing_agent, knowledge_assistant_agent, supporters_agent]
)

# Create FastAPI app
app = FastAPI(title="Multi-Agent Chatbot API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class ChatMessage(BaseModel):
    message: str
    user_id: str = "default_user"
    session_id: str = "default_session"

class ChatResponse(BaseModel):
    response: str
    status: str
    agents_used: List[str] = []
    metadata: Dict[str, Any] = {}

# Initialize session service and runner
session_service = InMemorySessionService()
runner = Runner(
    app_name="multi_agent_chatbot_distributed",
    agent=coordinator_agent,
    session_service=session_service
)

@app.get("/health")
async def health_check():
    """Health check endpoint with optimized status checking"""
    # Update agent statuses (with caching)
    await update_agent_statuses()
    
    return {
        "status": "healthy",
        "coordinator": "running",
        "a2a_agents": agent_statuses,
        "cache_info": {
            "last_updated": agent_status_cache["last_updated"],
            "cache_duration": agent_status_cache["cache_duration"]
        }
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(chat_message: ChatMessage):
    """Main chat endpoint that processes user messages with optimized performance"""
    try:
        # Update agent statuses before processing (with caching)
        await update_agent_statuses()
        
        # Get current agent status for the coordinator
        agent_status_info = await get_agent_status_info()
        
        # Update coordinator instruction with current agent status
        coordinator_agent.instruction = coordinator_agent.instruction.format(agent_status=agent_status_info)
        
        # Create a system message to remind the coordinator about agent status
        system_message = f"Current agent status:\n{agent_status_info}\n\nRemember: You can only route to ONLINE agents. If an agent is OFFLINE, inform the user that the service is currently unavailable."
        
        content = types.Content(
            role='user',
            parts=[types.Part(text=f"{system_message}\n\nUser query: {chat_message.message}")]
        )

        final_response_text = "No response generated"
        agents_used = []
        metadata = {}

        # Handle session management properly with async/await
        session = await session_service.get_session(
            app_name="multi_agent_chatbot_distributed",
            user_id=chat_message.user_id,
            session_id=chat_message.session_id
        )

        if session is None:
            # Create new session if it doesn't exist
            session = await session_service.create_session(
                app_name="multi_agent_chatbot_distributed",
                user_id=chat_message.user_id,
                state={"created_at": "2025-01-19T10:30:00Z"}
            )

        # Execute the agent and collect the final response
        async for event in runner.run_async(
            user_id=chat_message.user_id,
            session_id=session.id,
            new_message=content
        ):
            if hasattr(event, 'agent_name') and event.agent_name:
                agents_used.append(event.agent_name)
            
            if hasattr(event, 'content') and event.content:
                if hasattr(event.content, 'parts') and event.content.parts:
                    for part in event.content.parts:
                        if hasattr(part, 'text') and part.text:
                            final_response_text = part.text
                            break

            if hasattr(event, 'metadata') and event.metadata:
                metadata.update(event.metadata)

        # Add agent status information to metadata
        metadata["agent_statuses"] = agent_statuses

        return ChatResponse(
            response=final_response_text,
            status="success",
            agents_used=list(set(agents_used)),  # Remove duplicates
            metadata=metadata
        )

    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return ChatResponse(
            response=f"Sorry, I encountered an error: {str(e)}",
            status="error",
            agents_used=[],
            metadata={"error": str(e), "agent_statuses": agent_statuses}
        )

@app.get("/agent-status")
async def get_agent_status():
    """Get detailed agent status information"""
    await update_agent_statuses()
    
    return {
        "status": "success",
        "agents": {
            "data_processing": {
                "name": "Data Processing Agent",
                "status": agent_statuses.get("data_processing", "unknown"),
                "port": int(os.getenv("REMOTE_AGENT_1_PORT", 8001)),
                "capabilities": ["data_analysis", "report_generation", "statistics"]
            },
            "knowledge_assistant": {
                "name": "Knowledge Assistant Agent", 
                "status": agent_statuses.get("knowledge_assistant", "unknown"),
                "port": int(os.getenv("REMOTE_AGENT_2_PORT", 8002)),
                "capabilities": ["research", "education", "explanations"]
            },
            "supporters": {
                "name": "Supporters Agent",
                "status": agent_statuses.get("supporters", "unknown"),
                "port": int(os.getenv("REMOTE_AGENT_3_PORT", 8003)),
                "capabilities": ["supporter_management", "analytics", "engagement"]
            }
        },
        "coordinator": {
            "name": "Coordinator Agent",
            "status": "online",
            "capabilities": ["orchestration", "task_routing", "fallback_handling"]
        }
    }

async def cleanup():
    """Cleanup function to close HTTP client connections"""
    await http_client.aclose()

if __name__ == "__main__":
    import uvicorn
    import atexit
    
    # Register cleanup function
    atexit.register(lambda: asyncio.run(cleanup()))
    
    port = int(os.getenv("COORDINATOR_AGENT_PORT", 8000))
    uvicorn.run(app, host="127.0.0.1", port=port)
