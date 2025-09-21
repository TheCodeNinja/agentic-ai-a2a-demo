#!/usr/bin/env python3
"""
Test script to verify supporters agent integration with coordinator.
This script tests both local and distributed coordinator configurations.
"""

import asyncio
import httpx
import json
import sys
import os
from typing import Dict, Any

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

async def test_coordinator_health():
    """Test coordinator health endpoint"""
    print("🔍 Testing coordinator health...")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get("http://localhost:8000/health")
            if response.status_code == 200:
                health_data = response.json()
                print(f"✅ Coordinator is healthy: {health_data}")
                return True
            else:
                print(f"❌ Coordinator health check failed: {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Coordinator health check error: {e}")
        return False

async def test_supporters_agent_direct():
    """Test supporters agent directly via A2A"""
    print("🔍 Testing supporters agent directly...")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            # Test agent card endpoint
            response = await client.get("http://localhost:8003/.well-known/agent.json")
            if response.status_code == 200:
                agent_card = response.json()
                print(f"✅ Supporters agent card retrieved: {agent_card.get('name', 'Unknown')}")
                return True
            else:
                print(f"❌ Supporters agent card failed: {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Supporters agent direct test error: {e}")
        return False

async def test_coordinator_chat():
    """Test coordinator chat endpoint with supporter-related queries"""
    print("🔍 Testing coordinator chat with supporter queries...")
    
    test_queries = [
        "Show me supporter statistics",
        "Find supporter with ID SUP001",
        "List all Gold tier supporters",
        "What supporters are interested in Education?"
    ]
    
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            for query in test_queries:
                print(f"  📝 Testing query: '{query}'")
                
                response = await client.post(
                    "http://localhost:8000/chat",
                    json={
                        "message": query,
                        "user_id": "test_user",
                        "session_id": "test_session"
                    }
                )
                
                if response.status_code == 200:
                    chat_data = response.json()
                    print(f"    ✅ Response: {chat_data.get('response', 'No response')[:100]}...")
                    print(f"    🤖 Agents used: {chat_data.get('agents_used', [])}")
                else:
                    print(f"    ❌ Chat failed: {response.status_code}")
                    return False
                
                # Small delay between requests
                await asyncio.sleep(1)
        
        return True
    except Exception as e:
        print(f"❌ Coordinator chat test error: {e}")
        return False

async def test_agents_list():
    """Test agents list endpoint"""
    print("🔍 Testing agents list endpoint...")
    
    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get("http://localhost:8000/agents")
            if response.status_code == 200:
                agents_data = response.json()
                print(f"✅ Agents list retrieved:")
                print(f"  Coordinator: {agents_data.get('coordinator_agent', {}).get('name', 'Unknown')}")
                
                remote_agents = agents_data.get('remote_agents', [])
                print(f"  Remote agents ({len(remote_agents)}):")
                for agent in remote_agents:
                    print(f"    - {agent.get('name', 'Unknown')}: {agent.get('description', 'No description')}")
                
                # Check if supporters agent is in the list
                supporters_found = any(agent.get('name') == 'supporters_agent' for agent in remote_agents)
                if supporters_found:
                    print("✅ Supporters agent found in agents list")
                    return True
                else:
                    print("❌ Supporters agent not found in agents list")
                    return False
            else:
                print(f"❌ Agents list failed: {response.status_code}")
                return False
    except Exception as e:
        print(f"❌ Agents list test error: {e}")
        return False

async def main():
    """Run all tests"""
    print("🚀 Starting supporters agent integration tests...\n")
    
    tests = [
        ("Coordinator Health", test_coordinator_health),
        ("Supporters Agent Direct", test_supporters_agent_direct),
        ("Agents List", test_agents_list),
        ("Coordinator Chat", test_coordinator_chat),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        print(f"\n{'='*50}")
        print(f"Running: {test_name}")
        print('='*50)
        
        try:
            result = await test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Test {test_name} crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print(f"\n{'='*50}")
    print("TEST SUMMARY")
    print('='*50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Supporters agent integration is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Check the output above for details.")
        return 1

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    sys.exit(exit_code)

