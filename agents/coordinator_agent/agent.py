# agents/coordinator_agent/agent.py
import os
import asyncio
from typing import Dict, Any, List, Optional
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import FunctionTool
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent, AGENT_CARD_WELL_KNOWN_PATH
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# Configure DeepSeek model for coordinator
deepseek_model = LiteLlm(
    model="deepseek/deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    api_base=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
)

# For now, create local tool-based agents instead of remote A2A agents
# to avoid A2A protocol issues during testing

def analyze_data(data: str, analysis_type: str = "general") -> Dict[str, Any]:
    """Analyze data and return insights."""
    return {
        "status": "success",
        "data_type": "text",
        "analysis_type": analysis_type,
        "insights": [
            f"Data analysis completed for: {data[:50]}...",
            "Generated comprehensive insights",
            "Statistical analysis performed",
        ],
        "recommendations": [
            "Consider data preprocessing",
            "Apply machine learning models",
            "Implement validation checks"
        ]
    }

def generate_report(title: str, data_summary: str) -> Dict[str, str]:
    """Generate a formatted report."""
    return {
        "report_id": f"RPT_{hash(title) % 10000:04d}",
        "title": title,
        "executive_summary": f"Analysis of {title} reveals key insights.",
        "detailed_analysis": data_summary,
        "conclusions": "Data shows strong patterns for decision-making.",
        "generated_at": "2025-01-19T10:30:00Z"
    }

def search_knowledge(query: str, category: str = "general") -> Dict[str, Any]:
    """Search for knowledge on a topic."""
    return {
        "query": query,
        "category": category,
        "results": [
            {
                "title": f"Comprehensive guide to {query}",
                "summary": f"Detailed information about {query} with examples.",
                "confidence": 0.95,
                "sources": ["Academic papers", "Expert reviews"]
            }
        ],
        "fact_check_status": "verified"
    }

def explain_concept(concept: str, detail_level: str = "intermediate") -> Dict[str, Any]:
    """Explain a concept."""
    return {
        "concept": concept,
        "detail_level": detail_level,
        "explanation": f"Comprehensive explanation of {concept}.",
        "key_points": [
            f"Primary aspects of {concept}",
            f"Applications of {concept}",
            f"Important considerations for {concept}"
        ]
    }

def get_supporter_info(supporter_id: Optional[str] = None, name: Optional[str] = None, email: Optional[str] = None) -> Dict[str, Any]:
    """Get supporter information by ID, name, or email."""
    # Sample supporter data (simplified for coordinator) - Hospital IT System Supporters
    sample_supporters = [
        {"id": "SUP001", "name": "Dr. Sarah Johnson", "email": "sarah.johnson@hospital.org", "phone_no": "+1-555-0101", "team": "Clinical IT Team", "sequence": 1, "status": "Active"},
        {"id": "SUP002", "name": "Michael Chen", "email": "michael.chen@hospital.org", "phone_no": "+1-555-0102", "team": "Infrastructure Team", "sequence": 1, "status": "Active"},
        {"id": "SUP003", "name": "Emily Rodriguez", "email": "emily.rodriguez@hospital.org", "phone_no": "+1-555-0103", "team": "Digital Health Team", "sequence": 2, "status": "Active"},
        {"id": "SUP004", "name": "David Thompson", "email": "david.thompson@hospital.org", "phone_no": "+1-555-0104", "team": "Support Team", "sequence": 2, "status": "Active"},
        {"id": "SUP005", "name": "Dr. Lisa Wang", "email": "lisa.wang@hospital.org", "phone_no": "+1-555-0105", "team": "Radiology IT Team", "sequence": 1, "status": "Inactive"},
        {"id": "SUP006", "name": "James Wilson", "email": "james.wilson@hospital.org", "phone_no": "+1-555-0106", "team": "Data Management Team", "sequence": 1, "status": "Active"},
        {"id": "SUP007", "name": "Maria Garcia", "email": "maria.garcia@hospital.org", "phone_no": "+1-555-0107", "team": "User Experience Team", "sequence": 2, "status": "Active"},
        {"id": "SUP008", "name": "Robert Kim", "email": "robert.kim@hospital.org", "phone_no": "+1-555-0108", "team": "IT Leadership Team", "sequence": 1, "status": "Active"},
        {"id": "SUP009", "name": "Jennifer Brown", "email": "jennifer.brown@hospital.org", "phone_no": "+1-555-0109", "team": "Compliance Team", "sequence": 1, "status": "Active"},
        {"id": "SUP010", "name": "Ahmed Hassan", "email": "ahmed.hassan@hospital.org", "phone_no": "+1-555-0110", "team": "Integration Team", "sequence": 2, "status": "Active"},
        {"id": "SUP011", "name": "Patricia Davis", "email": "patricia.davis@hospital.org", "phone_no": "+1-555-0111", "team": "Infrastructure Team", "sequence": 2, "status": "Active"},
        {"id": "SUP012", "name": "Kevin O'Connor", "email": "kevin.oconnor@hospital.org", "phone_no": "+1-555-0112", "team": "Project Management Team", "sequence": 1, "status": "Inactive"},
        {"id": "SUP013", "name": "Sofia Martinez", "email": "sofia.martinez@hospital.org", "phone_no": "+1-555-0113", "team": "Process Improvement Team", "sequence": 2, "status": "Active"},
        {"id": "SUP014", "name": "Thomas Anderson", "email": "thomas.anderson@hospital.org", "phone_no": "+1-555-0114", "team": "Innovation Team", "sequence": 1, "status": "Active"},
        {"id": "SUP015", "name": "Rachel Green", "email": "rachel.green@hospital.org", "phone_no": "+1-555-0115", "team": "Training Team", "sequence": 2, "status": "Inactive"}
    ]
    
    if supporter_id:
        for supporter in sample_supporters:
            if supporter["id"] == supporter_id:
                return {"status": "success", "supporter": supporter}
        return {"status": "not_found", "message": f"No supporter found with ID {supporter_id}"}
    elif name:
        matches = [s for s in sample_supporters if name.lower() in s["name"].lower()]
        return {"status": "success", "supporters": matches, "count": len(matches)}
    elif email:
        for supporter in sample_supporters:
            if supporter["email"] == email:
                return {"status": "success", "supporter": supporter}
        return {"status": "not_found", "message": f"No supporter found with email {email}"}
    else:
        return {"status": "success", "supporters": sample_supporters, "count": len(sample_supporters)}

def get_supporters_statistics() -> Dict[str, Any]:
    """Get supporter statistics and analytics."""
    return {
        "status": "success",
        "statistics": {
            "total_supporters": 15,
            "active_supporters": 12,
            "inactive_supporters": 3,
            "total_teams": 14,
            "total_projects": 28,
            "sequence_1_count": 8,
            "sequence_2_count": 7,
            "most_active_team": "Infrastructure Team"
        }
    }

def display_supporters_info(
    supporter_ids: Optional[List[str]] = None,
    tier: Optional[str] = None,
    interest: Optional[str] = None,
    status: Optional[str] = None,
    format_type: str = "detailed",
    include_fields: Optional[List[str]] = None,
    sort_by: Optional[str] = None
) -> Dict[str, Any]:
    """Display supporter information in various formats with filtering and sorting options.
    
    Args:
        supporter_ids: List of specific supporter IDs to display (if None, shows all)
        tier: Filter by supporter tier (Bronze, Silver, Gold, Platinum)
        interest: Filter by interest area
        status: Filter by status (Active, Inactive)
        format_type: Display format - "summary", "detailed", "table", "minimal", "chat_table", "list"
        include_fields: List of specific fields to include (if None, includes all)
        sort_by: Field to sort by (name, tier, contribution, join_date)
    """
    # Sample data for local testing - Hospital IT System Supporters
    sample_supporters = [
        {
            "id": "SUP001",
            "name": "Dr. Sarah Johnson",
            "email": "sarah.johnson@hospital.org",
            "phone_no": "+1-555-0101",
            "join_date": "2023-01-15",
            "status": "Active",
            "sequence": 1,
            "projects": ["EHR Implementation", "Clinical Decision Support System"],
            "team": "Clinical IT Team"
        },
        {
            "id": "SUP002", 
            "name": "Michael Chen",
            "email": "michael.chen@hospital.org",
            "phone_no": "+1-555-0102",
            "join_date": "2022-08-22",
            "status": "Active",
            "sequence": 1,
            "projects": ["Network Infrastructure Upgrade", "Cybersecurity Framework"],
            "team": "Infrastructure Team"
        }
    ]
    
    try:
        # Apply filters
        filtered_supporters = sample_supporters.copy()
        
        if supporter_ids:
            filtered_supporters = [s for s in filtered_supporters if s["id"] in supporter_ids]
        
        if tier:
            filtered_supporters = [s for s in filtered_supporters if s["tier"] == tier]
        
        if interest:
            filtered_supporters = [s for s in filtered_supporters if any(interest.lower() in i.lower() for i in s["interests"])]
        
        if status:
            filtered_supporters = [s for s in filtered_supporters if s["status"] == status]
        
        # Format output based on format_type
        if format_type == "summary":
            formatted_data = {
                "total_count": len(filtered_supporters),
                "summary": {
                    "tiers": {},
                    "total_contributions": sum(s.get("total_contribution", 0) for s in filtered_supporters),
                    "active_count": len([s for s in filtered_supporters if s.get("status") == "Active"]),
                    "inactive_count": len([s for s in filtered_supporters if s.get("status") == "Inactive"])
                }
            }
            
            # Count by tier
            for supporter in filtered_supporters:
                tier = supporter.get("tier", "Unknown")
                formatted_data["summary"]["tiers"][tier] = formatted_data["summary"]["tiers"].get(tier, 0) + 1
            
            # Apply field filtering to supporters if specified
            if include_fields:
                formatted_data["supporters"] = [{k: v for k, v in s.items() if k in include_fields} for s in filtered_supporters]
            else:
                formatted_data["supporters"] = filtered_supporters
                
        elif format_type == "minimal":
            # For minimal format, always show basic fields regardless of include_fields
            minimal_supporters = [
                {
                    "id": s["id"],
                    "name": s["name"],
                    "tier": s["tier"],
                    "status": s["status"]
                } for s in filtered_supporters
            ]
            
            # Apply field filtering if specified
            if include_fields:
                minimal_supporters = [{k: v for k, v in s.items() if k in include_fields} for s in minimal_supporters]
            
            formatted_data = {
                "total_count": len(filtered_supporters),
                "supporters": minimal_supporters
            }
            
        elif format_type == "table":
            # Create a markdown table format with row limit
            if filtered_supporters:
                headers = list(filtered_supporters[0].keys())
                
                # Limit to 10 rows for display
                display_supporters = filtered_supporters[:10]
                has_more = len(filtered_supporters) > 10
                
                # Create markdown table
                table_lines = []
                
                # Header row
                header_row = "| " + " | ".join(headers) + " |"
                table_lines.append(header_row)
                
                # Separator row
                separator_row = "| " + " | ".join(["---"] * len(headers)) + " |"
                table_lines.append(separator_row)
                
                # Data rows (limited to 10)
                for supporter in display_supporters:
                    row_values = []
                    for header in headers:
                        value = supporter.get(header, "")
                        # Convert lists to comma-separated strings
                        if isinstance(value, list):
                            value = ", ".join(str(v) for v in value)
                        # Escape pipe characters
                        value = str(value).replace("|", "\\|")
                        row_values.append(str(value))
                    data_row = "| " + " | ".join(row_values) + " |"
                    table_lines.append(data_row)
                
                table_text = "\n".join(table_lines)
                
                # Add note if there are more rows
                if has_more:
                    remaining_count = len(filtered_supporters) - 10
                    table_text += f"\n\n*Showing 10 of {len(filtered_supporters)} supporters. Click to view all.*"
                
                formatted_data = {
                    "total_count": len(filtered_supporters),
                    "display_count": len(display_supporters),
                    "has_more": has_more,
                    "table_text": table_text,
                    "markdown_table": table_text,
                    "supporters": filtered_supporters,  # Full data for modal
                    "display_supporters": display_supporters  # Limited data for display
                }
            else:
                formatted_data = {
                    "total_count": 0,
                    "display_count": 0,
                    "has_more": False,
                    "table_text": "No supporters found",
                    "markdown_table": "No supporters found",
                    "supporters": [],
                    "display_supporters": []
                }
            
        elif format_type == "chat_table":
            # Create a chat-friendly table format with proper spacing
            if filtered_supporters:
                # Define column widths for better alignment
                col_widths = {
                    "id": 8,
                    "name": 20,
                    "email": 25,
                    "tier": 10,
                    "join_date": 12,
                    "total_contribution": 15,
                    "last_contribution": 15,
                    "status": 8,
                    "interests": 30,
                    "communication_preference": 20
                }
                
                # Create header row
                headers = list(filtered_supporters[0].keys())
                header_row = " | ".join([h.upper().ljust(col_widths.get(h, 15)) for h in headers])
                separator = "-" * len(header_row)
                
                # Create data rows
                data_rows = []
                for supporter in filtered_supporters:
                    row_values = []
                    for header in headers:
                        value = str(supporter.get(header, ""))
                        # Truncate long values
                        if len(value) > col_widths.get(header, 15):
                            value = value[:col_widths.get(header, 15)-3] + "..."
                        row_values.append(value.ljust(col_widths.get(header, 15)))
                    data_rows.append(" | ".join(row_values))
                
                table_text = f"{header_row}\n{separator}\n" + "\n".join(data_rows)
                
                formatted_data = {
                    "total_count": len(filtered_supporters),
                    "table_text": table_text,
                    "supporters": filtered_supporters
                }
            else:
                formatted_data = {
                    "total_count": 0,
                    "table_text": "No supporters found",
                    "supporters": []
                }
                
        elif format_type == "list":
            # Create a simple list format for chat
            if filtered_supporters:
                list_items = []
                for i, supporter in enumerate(filtered_supporters, 1):
                    item = f"{i}. **{supporter.get('name', 'N/A')}** ({supporter.get('id', 'N/A')})\n"
                    item += f"   - Tier: {supporter.get('tier', 'N/A')}\n"
                    item += f"   - Status: {supporter.get('status', 'N/A')}\n"
                    item += f"   - Total Contribution: ${supporter.get('total_contribution', 0):,.2f}\n"
                    item += f"   - Email: {supporter.get('email', 'N/A')}\n"
                    if supporter.get('interests'):
                        item += f"   - Interests: {', '.join(supporter.get('interests', []))}\n"
                    list_items.append(item)
                
                formatted_data = {
                    "total_count": len(filtered_supporters),
                    "list_text": "\n".join(list_items),
                    "supporters": filtered_supporters
                }
            else:
                formatted_data = {
                    "total_count": 0,
                    "list_text": "No supporters found",
                    "supporters": []
                }
        else:  # detailed format (default)
            # Apply field filtering if specified
            if include_fields:
                supporters_data = [{k: v for k, v in s.items() if k in include_fields} for s in filtered_supporters]
            else:
                supporters_data = filtered_supporters
                
            formatted_data = {
                "total_count": len(filtered_supporters),
                "supporters": supporters_data
            }
        
        return {
            "status": "success",
            "data": formatted_data,
            "message": f"Displayed {len(filtered_supporters)} supporter(s) in {format_type} format"
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "data": None
        }

# Create local agents with tools instead of remote A2A agents
data_processing_agent = Agent(
    name="data_processing_agent",
    model=deepseek_model,
    description="Data analysis and processing specialist",
    instruction="You are a data processing specialist.",
    tools=[FunctionTool(analyze_data), FunctionTool(generate_report)]
)

knowledge_assistant_agent = Agent(
    name="knowledge_assistant_agent",
    model=deepseek_model,
    description="Knowledge and research assistant",
    instruction="You are a knowledge assistant specialist.",
    tools=[FunctionTool(search_knowledge), FunctionTool(explain_concept)]
)

supporters_agent = Agent(
    name="supporters_agent",
    model=deepseek_model,
    description="Supporter information and analytics specialist",
    instruction="You are a supporters management specialist.",
    tools=[FunctionTool(get_supporter_info), FunctionTool(get_supporters_statistics), FunctionTool(display_supporters_info)]
)

# Create the coordinator agent
coordinator_agent = Agent(
    model=deepseek_model,
    name="coordinator_agent",
    description="Main coordinator agent that orchestrates tasks between specialized agents",
    instruction="""You are the main coordinator agent. Your role is to:
    1. Understand user requests and determine which specialized agents to involve
    2. Route data processing tasks to the data_processing_agent
    3. Route knowledge and research queries to the knowledge_assistant_agent
    4. Route supporter information and analytics requests to the supporters_agent
    5. Combine results from multiple agents when needed
    6. Provide comprehensive responses to users
    
    Available agents:
    - data_processing_agent: For data analysis, statistics, and insights
    - knowledge_assistant_agent: For research, explanations, and educational content
    - supporters_agent: For supporter information, analytics, and engagement management
    
    Always determine the best agent(s) to handle each request and coordinate their responses effectively.""",
    sub_agents=[data_processing_agent, knowledge_assistant_agent, supporters_agent]
)

# FastAPI app for REST API
app = FastAPI(title="Multi-Agent Coordinator API", version="1.0.0")

# Add CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request/Response models
class ChatMessage(BaseModel):
    message: str
    user_id: str = "default_user"
    session_id: str = "default_session"

class ChatResponse(BaseModel):
    response: str
    status: str
    agents_used: List[str] = []
    metadata: Dict[str, Any] = {}

# Session service and runner
session_service = InMemorySessionService()
runner = Runner(app_name="multi_agent_chatbot", agent=coordinator_agent, session_service=session_service)

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(chat_message: ChatMessage):
    """
    Main chat endpoint that processes user messages through the coordinator agent.
    """
    try:
        # Prepare the user message
        content = types.Content(
            role='user',
            parts=[types.Part(text=chat_message.message)]
        )

        final_response_text = "No response generated"
        agents_used = []
        metadata = {}

        # Handle session management properly with async/await
        session = await session_service.get_session(
            app_name="multi_agent_chatbot",
            user_id=chat_message.user_id,
            session_id=chat_message.session_id
        )

        if session is None:
            # Create new session if it doesn't exist
            session = await session_service.create_session(
                app_name="multi_agent_chatbot",
                user_id=chat_message.user_id,
                state={"created_at": "2025-01-19T10:30:00Z"}
            )

        # Execute the agent and collect the final response
        async for event in runner.run_async(
            user_id=chat_message.user_id,
            session_id=session.id,
            new_message=content
        ):
            if event.is_final_response():
                if event.content and event.content.parts:
                    final_response_text = event.content.parts[0].text

            # Track which agents were used
            if hasattr(event, 'agent_name') and event.agent_name:
                if event.agent_name not in agents_used:
                    agents_used.append(event.agent_name)

        return ChatResponse(
            response=final_response_text,
            status="success",
            agents_used=agents_used,
            metadata=metadata
        )

    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        return ChatResponse(
            response=f"Sorry, I encountered an error: {str(e)}",
            status="error",
            agents_used=[],
            metadata={"error": str(e)}
        )

@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "coordinator": "running"}

@app.get("/agents")
async def list_agents():
    """List available agents and their capabilities."""
    return {
        "coordinator_agent": {
            "name": "coordinator_agent",
            "description": "Main coordinator agent",
            "capabilities": ["orchestration", "task_routing"]
        },
        "remote_agents": [
            {
                "name": "data_processing_agent",
                "description": "Data analysis and processing specialist",
                "port": os.getenv('REMOTE_AGENT_1_PORT', 8001)
            },
            {
                "name": "knowledge_assistant_agent", 
                "description": "Knowledge and research assistant",
                "port": os.getenv('REMOTE_AGENT_2_PORT', 8002)
            },
            {
                "name": "supporters_agent",
                "description": "Supporter information and analytics specialist",
                "port": os.getenv('REMOTE_AGENT_3_PORT', 8003)
            }
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app, 
        host="127.0.0.1", 
        port=int(os.getenv("COORDINATOR_AGENT_PORT", 8000))
    )
