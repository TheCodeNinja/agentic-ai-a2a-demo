# agents/remote_agent_1/agent.py
import os
import asyncio
from typing import Dict, Any, List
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

def analyze_data(data: str, analysis_type: str = "general") -> Dict[str, Any]:
    """
    Analyze the provided data and return insights.
    
    Args:
        data: The data to analyze (JSON, CSV, or text format)
        analysis_type: Type of analysis to perform (general, statistical, trend)
    
    Returns:
        Dict containing analysis results and insights
    """
    try:
        # Simulate data analysis processing
        analysis_result = {
            "status": "success",
            "data_type": "text" if not data.startswith(("{", "[")) else "structured",
            "analysis_type": analysis_type,
            "insights": [
                f"Data contains {len(data.split())} words" if analysis_type == "general" else f"Statistical analysis of {analysis_type} data",
                "Processed successfully with advanced algorithms",
                "Recommendations generated based on patterns"
            ],
            "recommendations": [
                "Consider data preprocessing for better results",
                "Apply machine learning models for predictions",
                "Implement data validation checks"
            ],
            "metadata": {
                "processing_time": "0.5s",
                "confidence_score": 0.92,
                "data_quality": "high"
            }
        }
        return analysis_result
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "data_type": "unknown"
        }

def generate_report(title: str, data_summary: str) -> Dict[str, str]:
    """
    Generate a formatted report based on data analysis.
    
    Args:
        title: Report title
        data_summary: Summary of analyzed data
    
    Returns:
        Dict containing the formatted report
    """
    report = {
        "report_id": f"RPT_{hash(title + data_summary) % 10000:04d}",
        "title": title,
        "executive_summary": f"Analysis of {title} reveals key insights and trends.",
        "detailed_analysis": data_summary,
        "conclusions": "Data shows strong patterns that can inform decision-making.",
        "generated_at": "2025-09-19T10:30:00Z"
    }
    return report

# Create the data processing agent with tools
data_processing_agent = Agent(
    name="data_processing_agent",
    model=deepseek_model,
    description="Specialized agent for data analysis, processing, and insights generation",
    instruction="""You are a data processing specialist. Your capabilities include:
    - Analyzing data patterns and trends
    - Performing statistical analysis
    - Generating data insights and summaries
    - Processing structured and unstructured data
    - Creating data visualizations descriptions
    
    Always provide detailed analysis and actionable insights from the data you process.""",
    tools=[
        FunctionTool(analyze_data),
        FunctionTool(generate_report)
    ]
)

# Create A2A-compatible server
if __name__ == "__main__":
    a2a_app = to_a2a(data_processing_agent, port=int(os.getenv("REMOTE_AGENT_1_PORT", 8001)))
    
    # Run the server
    import uvicorn
    uvicorn.run(a2a_app, host="127.0.0.1", port=int(os.getenv("REMOTE_AGENT_1_PORT", 8001)))
