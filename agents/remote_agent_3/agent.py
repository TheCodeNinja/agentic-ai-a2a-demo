# agents/remote_agent_3/agent.py
import os
import asyncio
from typing import Dict, Any, List, Optional
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import FunctionTool
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from dotenv import load_dotenv

load_dotenv()

# Configure DeepSeek model
deepseek_model = LiteLlm(
    model="deepseek/deepseek-chat",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    api_base=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
)

# Sample supporters data - Hospital IT System Supporters
SAMPLE_SUPPORTERS_DATA = {
    "supporters": [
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
        },
        {
            "id": "SUP003",
            "name": "Emily Rodriguez",
            "email": "emily.rodriguez@hospital.org", 
            "phone_no": "+1-555-0103",
            "join_date": "2023-06-10",
            "status": "Active",
            "sequence": 2,
            "projects": ["Telemedicine Platform", "Remote Patient Monitoring"],
            "team": "Digital Health Team"
        },
        {
            "id": "SUP004",
            "name": "David Thompson",
            "email": "david.thompson@hospital.org",
            "phone_no": "+1-555-0104",
            "join_date": "2024-02-14",
            "status": "Active",
            "sequence": 2,
            "projects": ["IT Help Desk System", "User Training Program"],
            "team": "Support Team"
        },
        {
            "id": "SUP005",
            "name": "Dr. Lisa Wang",
            "email": "lisa.wang@hospital.org",
            "phone_no": "+1-555-0105",
            "join_date": "2021-11-03",
            "status": "Inactive",
            "sequence": 1,
            "projects": ["Medical Imaging System", "AI Diagnostics Platform"],
            "team": "Radiology IT Team"
        },
        {
            "id": "SUP006",
            "name": "James Wilson",
            "email": "james.wilson@hospital.org",
            "phone_no": "+1-555-0106",
            "join_date": "2023-09-12",
            "status": "Active",
            "sequence": 1,
            "projects": ["Data Analytics Platform", "Reporting Dashboard"],
            "team": "Data Management Team"
        },
        {
            "id": "SUP007",
            "name": "Maria Garcia",
            "email": "maria.garcia@hospital.org",
            "phone_no": "+1-555-0107",
            "join_date": "2024-05-20",
            "status": "Active",
            "sequence": 2,
            "projects": ["Patient Portal Redesign", "Mobile Health App"],
            "team": "User Experience Team"
        },
        {
            "id": "SUP008",
            "name": "Robert Kim",
            "email": "robert.kim@hospital.org",
            "phone_no": "+1-555-0108",
            "join_date": "2020-03-08",
            "status": "Active",
            "sequence": 1,
            "projects": ["Digital Transformation Strategy", "IT Governance Framework"],
            "team": "IT Leadership Team"
        },
        {
            "id": "SUP009",
            "name": "Jennifer Brown",
            "email": "jennifer.brown@hospital.org",
            "phone_no": "+1-555-0109",
            "join_date": "2022-12-01",
            "status": "Active",
            "sequence": 1,
            "projects": ["HIPAA Compliance Audit", "Security Risk Assessment"],
            "team": "Compliance Team"
        },
        {
            "id": "SUP010",
            "name": "Ahmed Hassan",
            "email": "ahmed.hassan@hospital.org",
            "phone_no": "+1-555-0110",
            "join_date": "2023-04-15",
            "status": "Active",
            "sequence": 2,
            "projects": ["API Integration Hub", "Interoperability Standards"],
            "team": "Integration Team"
        },
        {
            "id": "SUP011",
            "name": "Patricia Davis",
            "email": "patricia.davis@hospital.org",
            "phone_no": "+1-555-0111",
            "join_date": "2024-07-08",
            "status": "Active",
            "sequence": 2,
            "projects": ["Backup System Upgrade", "Disaster Recovery Plan"],
            "team": "Infrastructure Team"
        },
        {
            "id": "SUP012",
            "name": "Kevin O'Connor",
            "email": "kevin.oconnor@hospital.org",
            "phone_no": "+1-555-0112",
            "join_date": "2021-06-25",
            "status": "Inactive",
            "sequence": 1,
            "projects": ["Agile Implementation", "Project Management Office"],
            "team": "Project Management Team"
        },
        {
            "id": "SUP013",
            "name": "Sofia Martinez",
            "email": "sofia.martinez@hospital.org",
            "phone_no": "+1-555-0113",
            "join_date": "2023-11-30",
            "status": "Active",
            "sequence": 2,
            "projects": ["Workflow Automation", "Process Optimization"],
            "team": "Process Improvement Team"
        },
        {
            "id": "SUP014",
            "name": "Thomas Anderson",
            "email": "thomas.anderson@hospital.org",
            "phone_no": "+1-555-0114",
            "join_date": "2019-09-14",
            "status": "Active",
            "sequence": 1,
            "projects": ["AI/ML Healthcare Platform", "Predictive Analytics Engine"],
            "team": "Innovation Team"
        },
        {
            "id": "SUP015",
            "name": "Rachel Green",
            "email": "rachel.green@hospital.org",
            "phone_no": "+1-555-0115",
            "join_date": "2024-01-20",
            "status": "Inactive",
            "sequence": 2,
            "projects": ["Change Management Program", "User Adoption Initiative"],
            "team": "Training Team"
        }
    ],
    "teams": {
        "Clinical IT Team": {"description": "Manages clinical systems and EHR implementations", "lead": "Dr. Sarah Johnson"},
        "Infrastructure Team": {"description": "Handles network, servers, and core infrastructure", "lead": "Michael Chen"},
        "Digital Health Team": {"description": "Develops telemedicine and remote monitoring solutions", "lead": "Emily Rodriguez"},
        "Support Team": {"description": "Provides IT help desk and user support services", "lead": "David Thompson"},
        "Radiology IT Team": {"description": "Manages medical imaging and diagnostic systems", "lead": "Dr. Lisa Wang"},
        "Data Management Team": {"description": "Handles data analytics and reporting systems", "lead": "James Wilson"},
        "User Experience Team": {"description": "Designs patient-facing applications and portals", "lead": "Maria Garcia"},
        "IT Leadership Team": {"description": "Strategic IT planning and governance", "lead": "Robert Kim"},
        "Compliance Team": {"description": "Ensures HIPAA compliance and security standards", "lead": "Jennifer Brown"},
        "Integration Team": {"description": "Manages system integrations and APIs", "lead": "Ahmed Hassan"},
        "Project Management Team": {"description": "Oversees project delivery and methodologies", "lead": "Kevin O'Connor"},
        "Process Improvement Team": {"description": "Optimizes workflows and business processes", "lead": "Sofia Martinez"},
        "Innovation Team": {"description": "Explores AI/ML and emerging technologies", "lead": "Thomas Anderson"},
        "Training Team": {"description": "Provides user training and change management", "lead": "Rachel Green"}
    },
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

def get_supporter_info(supporter_id: Optional[str] = None, name: Optional[str] = None, email: Optional[str] = None) -> Dict[str, Any]:
    """
    Retrieve supporter information by ID, name, or email.
    
    Args:
        supporter_id: Supporter ID to search for
        name: Supporter name to search for (partial match)
        email: Supporter email to search for
    
    Returns:
        Dict containing supporter information or search results
    """
    try:
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        
        if supporter_id:
            # Search by exact ID
            for supporter in supporters:
                if supporter["id"] == supporter_id:
                    return {
                        "status": "success",
                        "supporter": supporter,
                        "message": f"Found supporter with ID {supporter_id}"
                    }
            return {
                "status": "not_found",
                "message": f"No supporter found with ID {supporter_id}"
            }
        
        elif name:
            # Search by name (partial match)
            matches = []
            for supporter in supporters:
                if name.lower() in supporter["name"].lower():
                    matches.append(supporter)
            
            if matches:
                return {
                    "status": "success",
                    "supporters": matches,
                    "count": len(matches),
                    "message": f"Found {len(matches)} supporter(s) matching '{name}'"
                }
            else:
                return {
                    "status": "not_found",
                    "message": f"No supporters found matching '{name}'"
                }
        
        elif email:
            # Search by exact email
            for supporter in supporters:
                if supporter["email"] == email:
                    return {
                        "status": "success",
                        "supporter": supporter,
                        "message": f"Found supporter with email {email}"
                    }
            return {
                "status": "not_found",
                "message": f"No supporter found with email {email}"
            }
        
        else:
            # Return all supporters
            return {
                "status": "success",
                "supporters": supporters,
                "count": len(supporters),
                "message": "Retrieved all supporters"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def get_supporters_by_team(team: str) -> Dict[str, Any]:
    """
    Get all supporters in a specific team.
    
    Args:
        team: Team name
    
    Returns:
        Dict containing supporters in the specified team
    """
    try:
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        team_supporters = [s for s in supporters if s["team"] == team]
        
        if team_supporters:
            return {
                "status": "success",
                "team": team,
                "supporters": team_supporters,
                "count": len(team_supporters),
                "message": f"Found {len(team_supporters)} supporter(s) in {team}"
            }
        else:
            return {
                "status": "not_found",
                "team": team,
                "message": f"No supporters found in {team}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def get_supporters_by_project(project: str) -> Dict[str, Any]:
    """
    Get supporters working on a specific project.
    
    Args:
        project: Project name to search for
    
    Returns:
        Dict containing supporters working on the specified project
    """
    try:
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        project_supporters = []
        
        for supporter in supporters:
            if any(project.lower() in p.lower() for p in supporter["projects"]):
                project_supporters.append(supporter)
        
        if project_supporters:
            return {
                "status": "success",
                "project": project,
                "supporters": project_supporters,
                "count": len(project_supporters),
                "message": f"Found {len(project_supporters)} supporter(s) working on {project}"
            }
        else:
            return {
                "status": "not_found",
                "project": project,
                "message": f"No supporters found working on {project}"
            }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def get_supporters_statistics() -> Dict[str, Any]:
    """
    Get comprehensive statistics about supporters.
    
    Returns:
        Dict containing supporter statistics and analytics
    """
    try:
        stats = SAMPLE_SUPPORTERS_DATA["statistics"]
        teams = SAMPLE_SUPPORTERS_DATA["teams"]
        
        # Calculate additional statistics
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        active_supporters = [s for s in supporters if s["status"] == "Active"]
        inactive_supporters = [s for s in supporters if s["status"] == "Inactive"]
        
        # Team distribution
        team_distribution = {}
        for team in teams.keys():
            count = len([s for s in supporters if s["team"] == team])
            team_distribution[team] = count
        
        # Project analysis
        all_projects = []
        for supporter in supporters:
            all_projects.extend(supporter["projects"])
        
        project_counts = {}
        for project in all_projects:
            project_counts[project] = project_counts.get(project, 0) + 1
        
        most_common_projects = sorted(project_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # Sequence distribution
        sequence_1_supporters = [s for s in supporters if s["sequence"] == 1]
        sequence_2_supporters = [s for s in supporters if s["sequence"] == 2]
        
        return {
            "status": "success",
            "statistics": {
                **stats,
                "active_count": len(active_supporters),
                "inactive_count": len(inactive_supporters),
                "team_distribution": team_distribution,
                "most_common_projects": most_common_projects,
                "sequence_distribution": {
                    "Sequence 1": len(sequence_1_supporters),
                    "Sequence 2": len(sequence_2_supporters)
                }
            },
            "message": "Retrieved comprehensive supporter statistics"
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def update_supporter_status(supporter_id: str, status: str) -> Dict[str, Any]:
    """
    Update supporter status (Active/Inactive).
    
    Args:
        supporter_id: Supporter ID to update
        status: New status (Active or Inactive)
    
    Returns:
        Dict containing update result
    """
    try:
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        
        for supporter in supporters:
            if supporter["id"] == supporter_id:
                old_status = supporter["status"]
                supporter["status"] = status
                return {
                    "status": "success",
                    "supporter_id": supporter_id,
                    "old_status": old_status,
                    "new_status": status,
                    "message": f"Successfully updated supporter {supporter_id} status from {old_status} to {status}"
                }
        
        return {
            "status": "not_found",
            "message": f"No supporter found with ID {supporter_id}"
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

def display_supporters_info(
    supporter_ids: Optional[List[str]] = None,
    team: Optional[str] = None,
    project: Optional[str] = None,
    status: Optional[str] = None,
    sequence: Optional[int] = None,
    format_type: str = "detailed",
    include_fields: Optional[List[str]] = None,
    sort_by: Optional[str] = None
) -> Dict[str, Any]:
    """
    Display supporter information in various formats with filtering and sorting options.
    
    Args:
        supporter_ids: List of specific supporter IDs to display (if None, shows all)
        team: Filter by team name
        project: Filter by project name
        status: Filter by status (Active, Inactive)
        sequence: Filter by sequence (1 or 2)
        format_type: Display format - "summary", "detailed", "table", "minimal", "chat_table", "list"
        include_fields: List of specific fields to include (if None, includes all)
        sort_by: Field to sort by (name, team, sequence, join_date)
    
    Returns:
        Dict containing formatted supporter information
    """
    try:
        supporters = SAMPLE_SUPPORTERS_DATA["supporters"]
        
        # Apply filters
        filtered_supporters = supporters.copy()
        
        if supporter_ids:
            filtered_supporters = [s for s in filtered_supporters if s["id"] in supporter_ids]
        
        if team:
            filtered_supporters = [s for s in filtered_supporters if s["team"] == team]
        
        if project:
            filtered_supporters = [s for s in filtered_supporters if any(project.lower() in p.lower() for p in s["projects"])]
        
        if status:
            filtered_supporters = [s for s in filtered_supporters if s["status"] == status]
        
        if sequence is not None:
            filtered_supporters = [s for s in filtered_supporters if s["sequence"] == sequence]
        
        # Apply sorting
        if sort_by:
            if sort_by == "name":
                filtered_supporters.sort(key=lambda x: x["name"])
            elif sort_by == "team":
                filtered_supporters.sort(key=lambda x: x["team"])
            elif sort_by == "sequence":
                filtered_supporters.sort(key=lambda x: x["sequence"])
            elif sort_by == "join_date":
                filtered_supporters.sort(key=lambda x: x["join_date"], reverse=True)
        
        # Format output based on format_type
        if format_type == "summary":
            formatted_data = {
                "total_count": len(filtered_supporters),
                "summary": {
                    "teams": {},
                    "sequences": {},
                    "total_projects": sum(len(s.get("projects", [])) for s in filtered_supporters),
                    "active_count": len([s for s in filtered_supporters if s.get("status") == "Active"]),
                    "inactive_count": len([s for s in filtered_supporters if s.get("status") == "Inactive"])
                }
            }
            
            # Count by team
            for supporter in filtered_supporters:
                team = supporter.get("team", "Unknown")
                formatted_data["summary"]["teams"][team] = formatted_data["summary"]["teams"].get(team, 0) + 1
            
            # Count by sequence
            for supporter in filtered_supporters:
                sequence = supporter.get("sequence", "Unknown")
                formatted_data["summary"]["sequences"][f"Sequence {sequence}"] = formatted_data["summary"]["sequences"].get(f"Sequence {sequence}", 0) + 1
            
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
                    "team": s["team"],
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
                    "phone_no": 15,
                    "team": 20,
                    "join_date": 12,
                    "status": 8,
                    "sequence": 10,
                    "projects": 40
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
                    item += f"   - Team: {supporter.get('team', 'N/A')}\n"
                    item += f"   - Status: {supporter.get('status', 'N/A')}\n"
                    item += f"   - Sequence: {supporter.get('sequence', 'N/A')}\n"
                    item += f"   - Phone: {supporter.get('phone_no', 'N/A')}\n"
                    item += f"   - Email: {supporter.get('email', 'N/A')}\n"
                    if supporter.get('projects'):
                        item += f"   - Projects: {', '.join(supporter.get('projects', []))}\n"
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
        
        # Add metadata
        formatted_data["metadata"] = {
            "filters_applied": {
                "supporter_ids": supporter_ids,
                "team": team,
                "project": project,
                "status": status,
                "sequence": sequence
            },
            "format_type": format_type,
            "include_fields": include_fields,
            "sort_by": sort_by,
            "generated_at": "2025-01-19T10:30:00Z"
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

# Create the supporters agent with tools
supporters_agent = Agent(
    name="supporters_agent",
    model=deepseek_model,
    description="Specialized agent for managing hospital IT system supporters, analytics, and engagement",
    instruction="""You are a hospital IT supporters management specialist. Your capabilities include:
    - Retrieving supporter information by ID, name, or email
    - Analyzing supporter data by tier, interests, and status
    - Providing comprehensive supporter statistics and analytics
    - Managing supporter status and engagement
    - Generating insights about hospital IT supporter demographics and preferences
    - Supporting hospital IT projects, network infrastructure, and system implementations
    
    Always provide detailed, accurate information about hospital IT supporters and help with supporter relationship management for healthcare technology initiatives.""",
    tools=[
        FunctionTool(get_supporter_info),
        FunctionTool(get_supporters_by_team),
        FunctionTool(get_supporters_by_project),
        FunctionTool(get_supporters_statistics),
        FunctionTool(update_supporter_status),
        FunctionTool(display_supporters_info)
    ]
)

# Create A2A-compatible server
if __name__ == "__main__":
    a2a_app = to_a2a(supporters_agent, port=int(os.getenv("REMOTE_AGENT_3_PORT", 8003)))
    
    # Run the server
    import uvicorn
    uvicorn.run(a2a_app, host="127.0.0.1", port=int(os.getenv("REMOTE_AGENT_3_PORT", 8003)))
