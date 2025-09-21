# agents/remote_agent_2/agent.py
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

def search_knowledge(query: str, category: str = "general") -> Dict[str, Any]:
    """
    Search for knowledge on a specific topic.
    
    Args:
        query: The search query or question
        category: Category of knowledge (science, technology, history, etc.)
    
    Returns:
        Dict containing search results and relevant information
    """
    try:
        # Simulate knowledge search
        knowledge_result = {
            "query": query,
            "category": category,
            "results": [
                {
                    "title": f"Comprehensive guide to {query}",
                    "summary": f"Detailed information about {query} with practical examples and explanations.",
                    "confidence": 0.95,
                    "sources": ["Academic papers", "Expert reviews", "Documentation"]
                },
                {
                    "title": f"Advanced concepts in {query}",
                    "summary": f"Deep dive into advanced aspects of {query} for better understanding.",
                    "confidence": 0.88,
                    "sources": ["Research publications", "Case studies"]
                }
            ],
            "related_topics": [
                f"Fundamentals of {query}",
                f"{query} best practices",
                f"Future trends in {query}"
            ],
            "fact_check_status": "verified"
        }
        return knowledge_result
    except Exception as e:
        return {
            "status": "error",
            "message": str(e),
            "query": query
        }

def explain_concept(concept: str, detail_level: str = "intermediate") -> Dict[str, Any]:
    """
    Provide detailed explanation of a concept.
    
    Args:
        concept: The concept to explain
        detail_level: Level of detail (basic, intermediate, advanced)
    
    Returns:
        Dict containing structured explanation
    """
    explanations = {
        "basic": f"Simple overview: {concept} is a fundamental concept that...",
        "intermediate": f"Detailed explanation: {concept} involves multiple aspects including...",
        "advanced": f"Comprehensive analysis: {concept} encompasses complex interactions and..."
    }
    
    explanation = {
        "concept": concept,
        "detail_level": detail_level,
        "explanation": explanations.get(detail_level, explanations["intermediate"]),
        "key_points": [
            f"Primary characteristic of {concept}",
            f"Important applications of {concept}",
            f"Common misconceptions about {concept}"
        ],
        "examples": [
            f"Real-world example of {concept}",
            f"Practical application of {concept}"
        ],
        "further_reading": [
            f"Advanced {concept} techniques",
            f"{concept} in practice"
        ]
    }
    return explanation

# Create the knowledge assistant agent with tools
knowledge_assistant_agent = Agent(
    name="knowledge_assistant_agent",
    model=deepseek_model,
    description="Specialized agent for knowledge retrieval, research, and educational assistance",
    instruction="""You are a knowledge assistant specialist. Your capabilities include:
    - Providing comprehensive explanations on various topics
    - Researching and synthesizing information
    - Answering complex questions with detailed responses
    - Offering educational content and tutorials
    - Fact-checking and verification
    
    Always provide accurate, well-structured, and educational responses.""",
    tools=[
        FunctionTool(search_knowledge),
        FunctionTool(explain_concept)
    ]
)

# Create A2A-compatible server
if __name__ == "__main__":
    a2a_app = to_a2a(knowledge_assistant_agent, port=int(os.getenv("REMOTE_AGENT_2_PORT", 8002)))
    
    # Run the server
    import uvicorn
    uvicorn.run(a2a_app, host="127.0.0.1", port=int(os.getenv("REMOTE_AGENT_2_PORT", 8002)))
