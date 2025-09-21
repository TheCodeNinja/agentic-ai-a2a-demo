# Multi-Agent AI Chatbot with Google ADK

A sophisticated multi-agent system built with Google ADK (Agent Development Kit) version 1.12.0, featuring A2A (Agent-to-Agent) protocol communication, DeepSeek LLM integration, and a modern React TypeScript frontend.

## Features

- **Multi-Agent Architecture**: Three specialized AI agents working together
- **A2A Protocol**: Seamless agent-to-agent communication using Google ADK
- **DeepSeek LLM Integration**: Powered by DeepSeek models via LiteLLM
- **Modern React Frontend**: Beautiful, responsive TypeScript UI
- **Real-time Communication**: Live chat interface with agent status indicators
- **Specialized Agents**:
  - **Data Processing Agent**: Handles data analysis, statistics, and insights
  - **Knowledge Assistant Agent**: Provides research, explanations, and educational content
  - **Coordinator Agent**: Orchestrates tasks and routes requests

## Quick Start

1. **Setup Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Configure API Keys**:
   ```bash
   cp env.example .env
   # Edit .env with your DeepSeek API key
   ```

3. **Setup Frontend**:
   ```bash
   cd frontend
   npm install
   cd ..
   ```

4. **Start All Services**:
   ```bash
   ./scripts/start_agents.sh
   ```

5. **Access the Application**:
   - Frontend: http://localhost:3000
   - API: http://localhost:8000

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────────┐
│   React Frontend │    │ Coordinator Agent │    │  Remote Agents      │
│   (Port 3000)   │◄──►│   (Port 8000)    │◄──►│  (Ports 8001, 8002) │
└─────────────────┘    └──────────────────┘    └─────────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │   DeepSeek LLM   │
                    │   (via LiteLLM)  │
                    └──────────────────┘
```

## Technology Stack

- **Backend**: Python, FastAPI, Google ADK 1.12.0
- **AI Models**: DeepSeek via LiteLLM
- **Frontend**: React 18, TypeScript, Axios
- **Communication**: A2A Protocol, HTTP REST API
- **Styling**: CSS3 with modern gradients and animations

## API Endpoints

- `POST /chat` - Main chat endpoint
- `GET /health` - Health check
- `GET /agents` - List available agents

## Development

The project is structured as follows:

```
multi-agent-chatbot/
├── agents/
│   ├── coordinator_agent/     # Main orchestrator
│   ├── remote_agent_1/        # Data processing specialist
│   └── remote_agent_2/        # Knowledge assistant
├── frontend/                  # React TypeScript UI
├── scripts/                   # Startup/stop scripts
└── requirements.txt           # Python dependencies
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue in the repository.

