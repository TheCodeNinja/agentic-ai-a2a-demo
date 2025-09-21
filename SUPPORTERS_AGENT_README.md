# Supporters Agent Integration

This document describes the integration of a new supporters agent into the multi-agent chatbot system using A2A (Agent-to-Agent) communication.

## Overview

The supporters agent (`remote_agent_3`) is a specialized agent that manages supporter information, analytics, and engagement. It communicates with the coordinator agent via the A2A protocol and provides comprehensive supporter management capabilities.

## Features

### Supporter Management
- **Individual Supporter Lookup**: Find supporters by ID, name, or email
- **Tier-based Filtering**: Filter supporters by tier (Bronze, Silver, Gold, Platinum)
- **Interest-based Search**: Find supporters interested in specific topics
- **Status Management**: Update supporter status (Active/Inactive)

### Analytics & Statistics
- **Comprehensive Statistics**: Total supporters, contributions, averages
- **Tier Distribution**: Breakdown of supporters by tier
- **Interest Analysis**: Most common interests and preferences
- **Communication Preferences**: Analysis of preferred communication methods

### Sample Data
The agent comes with realistic sample data including:
- 5 sample supporters with different tiers and interests
- Tier definitions with contribution ranges and benefits
- Statistical summaries and analytics

## Architecture

```
┌─────────────────┐    A2A     ┌─────────────────┐
│  Coordinator    │◄──────────►│  Supporters     │
│     Agent       │            │     Agent       │
│   (Port 8000)   │            │   (Port 8003)   │
└─────────────────┘            └─────────────────┘
         │
         │ HTTP
         ▼
┌─────────────────┐
│   React         │
│   Frontend      │
│ (Port 3000)     │
└─────────────────┘
```

## File Structure

```
multi-agent-chatbot/
├── agents/
│   ├── coordinator_agent/
│   │   ├── agent.py                    # Local coordinator (includes supporters)
│   │   └── agent_distributed.py       # A2A coordinator (includes supporters)
│   └── remote_agent_3/
│       └── agent.py                   # Supporters agent with A2A server
├── start_agent3.sh                    # Start script for supporters agent
├── test_supporters_integration.py     # Integration test script
└── SUPPORTERS_AGENT_README.md         # This file
```

## Configuration

### Environment Variables
Add to your `.env` file:
```bash
REMOTE_AGENT_3_PORT=8003
```

### Port Configuration
- **Supporters Agent**: Port 8003
- **Coordinator Agent**: Port 8000
- **Frontend**: Port 3000

## Usage

### Starting the Supporters Agent

```bash
# Make sure you're in the project root
cd /path/to/multi-agent-chatbot

# Start the supporters agent
./start_agent3.sh
```

### Starting All Agents

```bash
# Start all agents (coordinator + remote agents)
./scripts/start_distributed.sh

# Or start individually:
./start_coordinator.sh  # Coordinator on port 8000
./start_agent1.sh       # Data processing on port 8001
./start_agent2.sh       # Knowledge assistant on port 8002
./start_agent3.sh       # Supporters on port 8003
```

### Testing the Integration

```bash
# Run the integration test
python test_supporters_integration.py
```

## API Endpoints

### Supporters Agent (Port 8003)
- `GET /.well-known/agent.json` - Agent card for A2A discovery

### Coordinator Agent (Port 8000)
- `POST /chat` - Main chat endpoint (routes to supporters agent)
- `GET /health` - Health check (includes supporters agent status)
- `GET /agents` - List all available agents

## Sample Queries

The coordinator agent can now handle supporter-related queries:

```
"Show me supporter statistics"
"Find supporter with ID SUP001"
"List all Gold tier supporters"
"What supporters are interested in Education?"
"Update supporter SUP002 status to Inactive"
"Get supporters by tier Platinum"
"Display supporters in summary format"
"Show me a minimal list of all supporters"
"Display Gold tier supporters in table format"
"Show only name and tier for all supporters"
"Display supporters sorted by contribution amount"
"Show active supporters only in detailed format"
"Display supporters in chat table format"
"Show me supporters as a numbered list"
"Display Gold tier supporters in list format"
"Show supporters in a chat-friendly table"
```

## Display Functionality

The supporters agent now includes a powerful `display_supporters_info()` function that provides flexible ways to view supporter data:

### Format Types
- **`detailed`** (default): Complete supporter information with all fields
- **`summary`**: Overview with statistics, tier counts, and contribution totals
- **`minimal`**: Basic info (ID, name, tier, status) for quick reference
- **`table`**: Structured table format with headers and rows
- **`chat_table`**: **NEW** - Chat-friendly table with proper spacing and alignment
- **`list`**: **NEW** - Numbered list format optimized for chat interfaces

### Filtering Options
- **`supporter_ids`**: Show specific supporters by ID
- **`tier`**: Filter by supporter tier (Bronze, Silver, Gold, Platinum)
- **`interest`**: Filter by interest areas
- **`status`**: Filter by status (Active, Inactive)
- **`include_fields`**: Show only specific fields
- **`sort_by`**: Sort by name, tier, contribution, or join_date

### Example Usage
```python
# Show all supporters in summary format
display_supporters_info(format_type="summary")

# Show Gold tier supporters in minimal format
display_supporters_info(tier="Gold", format_type="minimal")

# Show supporters in chat-friendly table format
display_supporters_info(format_type="chat_table")

# Show supporters as a numbered list (great for chat)
display_supporters_info(format_type="list")

# Show only name and tier fields, sorted by contribution
display_supporters_info(
    include_fields=["name", "tier", "total_contribution"],
    sort_by="contribution",
    format_type="minimal"
)

# Show active supporters interested in Education
display_supporters_info(
    interest="Education",
    status="Active",
    format_type="detailed"
)
```

### Chat-Optimized Formats

The new `chat_table` and `list` formats are specifically designed for chat interfaces:

- **`chat_table`**: Creates properly aligned tables with consistent spacing that render well in chat
- **`list`**: Creates numbered lists with detailed supporter information in a readable format

These formats avoid markdown table syntax that may not render properly in all chat interfaces.

## Sample Data

### Teams - Hospital IT System Support
- **Clinical IT Team**: Manages clinical systems and EHR implementations
- **Infrastructure Team**: Handles network, servers, and core infrastructure
- **Digital Health Team**: Develops telemedicine and remote monitoring solutions
- **Support Team**: Provides IT help desk and user support services
- **Radiology IT Team**: Manages medical imaging and diagnostic systems
- **Data Management Team**: Handles data analytics and reporting systems
- **User Experience Team**: Designs patient-facing applications and portals
- **IT Leadership Team**: Strategic IT planning and governance
- **Compliance Team**: Ensures HIPAA compliance and security standards
- **Integration Team**: Manages system integrations and APIs
- **Project Management Team**: Oversees project delivery and methodologies
- **Process Improvement Team**: Optimizes workflows and business processes
- **Innovation Team**: Explores AI/ML and emerging technologies
- **Training Team**: Provides user training and change management

### Sample Supporters - Hospital IT System Supporters
1. **Dr. Sarah Johnson** (Clinical IT Team, Sequence 1) - EHR Implementation, Clinical Decision Support System
2. **Michael Chen** (Infrastructure Team, Sequence 1) - Network Infrastructure Upgrade, Cybersecurity Framework
3. **Emily Rodriguez** (Digital Health Team, Sequence 2) - Telemedicine Platform, Remote Patient Monitoring
4. **David Thompson** (Support Team, Sequence 2) - IT Help Desk System, User Training Program
5. **Dr. Lisa Wang** (Radiology IT Team, Sequence 1) - Medical Imaging System, AI Diagnostics Platform

## A2A Communication

The supporters agent uses the A2A protocol for communication:

1. **Agent Discovery**: Coordinator discovers supporters agent via `/.well-known/agent.json`
2. **Tool Invocation**: Coordinator calls supporter management tools
3. **Response Handling**: Supporters agent returns structured data
4. **Error Handling**: Graceful handling of communication failures

## Error Handling

The integration includes comprehensive error handling:
- **Connection Failures**: Graceful degradation when supporters agent is unavailable
- **Data Validation**: Input validation for all supporter queries
- **Status Reporting**: Clear status reporting in health checks

## Development

### Adding New Supporter Functions

1. Add new function to `agents/remote_agent_3/agent.py`
2. Create `FunctionTool` wrapper
3. Add to supporters agent's tools list
4. Update coordinator agent instructions if needed

### Modifying Sample Data

Edit the `SAMPLE_SUPPORTERS_DATA` dictionary in `agents/remote_agent_3/agent.py` to modify:
- Supporter information
- Tier definitions
- Statistics calculations

## Troubleshooting

### Common Issues

1. **Port Conflicts**: Ensure port 8003 is available
2. **A2A Discovery**: Check that `/.well-known/agent.json` is accessible
3. **Environment Variables**: Verify `REMOTE_AGENT_3_PORT` is set
4. **Dependencies**: Ensure all Python packages are installed

### Debug Commands

```bash
# Check if supporters agent is running
curl http://localhost:8003/.well-known/agent.json

# Test coordinator health
curl http://localhost:8000/health

# Test chat endpoint
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Show me supporter statistics", "user_id": "test", "session_id": "test"}'
```

## Future Enhancements

- **Database Integration**: Replace sample data with real database
- **Authentication**: Add authentication for supporter data access
- **Real-time Updates**: WebSocket support for real-time supporter updates
- **Advanced Analytics**: Machine learning-based supporter insights
- **Integration APIs**: REST APIs for external system integration
