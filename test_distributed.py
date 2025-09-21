#!/usr/bin/env python3
"""
Test script for the distributed multi-agent system with A2A protocol
"""

import requests
import json
import time

def test_agent_card(agent_name, port):
    """Test if agent card is accessible"""
    try:
        url = f"http://localhost:{port}/.well-known/agent.json"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            card_data = response.json()
            print(f"✅ {agent_name} agent card accessible")
            print(f"   Name: {card_data.get('name', 'N/A')}")
            print(f"   Description: {card_data.get('description', 'N/A')}")
            return True
        else:
            print(f"❌ {agent_name} agent card returned status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ {agent_name} agent card error: {e}")
        return False

def test_health_endpoint():
    """Test coordinator health endpoint"""
    try:
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Coordinator health check passed")
            print(f"   Status: {data.get('status', 'N/A')}")
            print(f"   A2A Agents: {data.get('a2a_agents', {})}")
            return True
        else:
            print(f"❌ Health check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False

def test_chat_endpoint():
    """Test chat endpoint with A2A agent communication"""
    try:
        payload = {
            "message": "Create a report on website traffic patterns",
            "user_id": "test_user",
            "session_id": "test_session"
        }
        
        response = requests.post(
            "http://localhost:8000/chat",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat endpoint working")
            print(f"   Response: {data.get('response', 'N/A')[:100]}...")
            print(f"   Agents used: {data.get('agents_used', [])}")
            print(f"   Status: {data.get('status', 'N/A')}")
            return True
        else:
            print(f"❌ Chat endpoint failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Chat endpoint error: {e}")
        return False

def main():
    print("🧪 Testing Distributed Multi-Agent System with A2A Protocol")
    print("=" * 60)
    
    # Test agent cards
    print("\n📋 Testing Agent Cards:")
    print("-" * 30)
    agent1_ok = test_agent_card("data_processing_agent", 8001)
    agent2_ok = test_agent_card("knowledge_assistant_agent", 8002)
    
    # Test coordinator health
    print("\n🏥 Testing Coordinator Health:")
    print("-" * 30)
    health_ok = test_health_endpoint()
    
    # Test chat endpoint
    print("\n💬 Testing Chat Endpoint:")
    print("-" * 30)
    chat_ok = test_chat_endpoint()
    
    # Summary
    print("\n📊 Test Results:")
    print("=" * 60)
    print(f"Data Processing Agent Card: {'✅' if agent1_ok else '❌'}")
    print(f"Knowledge Assistant Agent Card: {'✅' if agent2_ok else '❌'}")
    print(f"Coordinator Health: {'✅' if health_ok else '❌'}")
    print(f"Chat Endpoint: {'✅' if chat_ok else '❌'}")
    
    if all([agent1_ok, agent2_ok, health_ok, chat_ok]):
        print("\n🎉 All tests passed! Distributed A2A system is working!")
        print("🌐 Open http://localhost:3000 to test the frontend")
    else:
        print("\n⚠️  Some tests failed. Check the logs above for details.")
        print("💡 Make sure all agents are running:")
        print("   ./scripts/start_distributed.sh")

if __name__ == "__main__":
    main()
