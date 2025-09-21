# Multi-Agent AI Chatbot Installation Guide

## Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn
- DeepSeek API Key

## Setup Instructions

### 1. Clone and Setup Python Environment
```bash
git clone <your-repo>
cd multi-agent-chatbot

# Create virtual environment  
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Environment Configuration
Copy `env.example` to `.env` and fill in your API keys:
```bash
cp env.example .env
```

Edit `.env` with your DeepSeek API key:
```
DEEPSEEK_API_KEY=your_actual_deepseek_api_key_here
```

### 3. Setup React Frontend
```bash
cd frontend
npm install
cd ..
```

### 4. Make Scripts Executable
```bash
chmod +x scripts/start_agents.sh
chmod +x scripts/stop_agents.sh
```

### 5. Start the System
```bash
./scripts/start_agents.sh
```

### 6. Access the Application
- Frontend: http://localhost:3000
- Coordinator API: http://localhost:8000
- Remote Agent 1: http://localhost:8001  
- Remote Agent 2: http://localhost:8002

## Usage Examples

Try these queries in the chatbot:
- "Analyze this data: sales figures from Q1 to Q4"
- "Explain machine learning concepts for beginners"
- "Process this CSV data and generate insights"
- "Research the latest trends in artificial intelligence"

## Architecture

The system consists of:
1. **Coordinator Agent** (port 8000): Routes requests and orchestrates responses
2. **Data Processing Agent** (port 8001): Handles data analysis tasks
3. **Knowledge Assistant Agent** (port 8002): Provides research and explanations  
4. **React Frontend** (port 3000): User interface for chatbot interactions

All agents communicate using Google ADK's A2A (Agent-to-Agent) protocol and are powered by DeepSeek's LLM models via LiteLLM integration.

