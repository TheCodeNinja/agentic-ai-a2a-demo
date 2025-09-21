#!/usr/bin/env python3
"""
Simple test script to verify the React app is working
"""
import requests
import json

def test_react_app():
    """Test if React app is accessible"""
    try:
        response = requests.get('http://localhost:3000')
        print(f"React app status: {response.status_code}")
        if response.status_code == 200:
            print("✅ React app is running and accessible")
            return True
        else:
            print("❌ React app returned error status")
            return False
    except Exception as e:
        print(f"❌ React app not accessible: {e}")
        return False

def test_api_health():
    """Test API health endpoint"""
    try:
        response = requests.get('http://localhost:8000/health')
        print(f"API health status: {response.status_code}")
        if response.status_code == 200:
            print("✅ API is running")
            print(f"Response: {response.json()}")
            return True
        else:
            print("❌ API returned error status")
            return False
    except Exception as e:
        print(f"❌ API not accessible: {e}")
        return False

def test_chat_endpoint():
    """Test chat endpoint with simple message"""
    try:
        payload = {
            "message": "Hello, this is a test",
            "user_id": "test_user",
            "session_id": "test_session"
        }
        response = requests.post(
            'http://localhost:8000/chat',
            headers={'Content-Type': 'application/json'},
            data=json.dumps(payload)
        )
        print(f"Chat endpoint status: {response.status_code}")
        print(f"Response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Chat endpoint error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Multi-Agent Chatbot System")
    print("=" * 50)
    
    react_ok = test_react_app()
    api_ok = test_api_health()
    chat_ok = test_chat_endpoint()
    
    print("\n📊 Test Results:")
    print(f"React App: {'✅' if react_ok else '❌'}")
    print(f"API Health: {'✅' if api_ok else '❌'}")
    print(f"Chat Endpoint: {'✅' if chat_ok else '❌'}")
    
    if react_ok and api_ok:
        print("\n🎉 System is running! Open http://localhost:3000 in your browser")
    else:
        print("\n⚠️  Some components are not working properly")

