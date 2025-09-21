import React, { useState, useEffect, useRef, useCallback, useMemo, memo } from 'react';
import axios from 'axios';
import { Bot, Database, BookOpen, Zap, Sparkles } from 'lucide-react';
import './App.css';

// Components
import Header from './components/Header';
import Sidebar from './components/Sidebar';
import ChatMessage from './components/ChatMessage';
import ChatInput from './components/ChatInput';

// Memoized Messages Container Component
const MessagesContainer = memo(({ messages, isLoading }: { messages: ChatMessageData[], isLoading: boolean }) => {
  const renderedMessages = useMemo(() => 
    messages.map((message, index) => (
      <ChatMessage key={index} message={message} />
    )), [messages]
  );

  return (
    <div className="messages-container">
      {messages.length === 0 ? (
        <div className="message assistant">
          <div className="message-avatar">
            <Bot size={20} />
          </div>
          
          <div className="message-content">
            <div className="message-header">
              <span className="message-sender">AI Assistant</span>
              <span className="message-time">{new Date().toLocaleTimeString()}</span>
            </div>
            
            <div className="message-bubble">
              <div className="message-body">
                <h2>🤖 Welcome to Multi-Agent AI Assistant</h2>
                <p>I'm powered by specialized AI agents working together to help you with data analysis, research, and complex queries.</p>
                
                <h3>Available Agents:</h3>
                <ul>
                  <li><strong>📊 Data Processing Agent</strong> - Specialized in data analysis, processing, and generating comprehensive reports with actionable insights</li>
                  <li><strong>🧠 Knowledge Assistant Agent</strong> - Expert in research, education, and providing detailed explanations on complex topics</li>
                  <li><strong>✨ Supporters Agent</strong> - Manages supporter data, tracks contributions, and provides insights on community engagement</li>
                  <li><strong>🎯 Coordinator Agent</strong> - Intelligent orchestrator that understands your requests and delegates tasks to the most appropriate specialized agents</li>
                </ul>
                
                <h3>Try asking me:</h3>
                <ul>
                  <li>📊 "Create a report on website traffic patterns for the last quarter"</li>
                  <li>🧠 "Explain how machine learning algorithms work"</li>
                  <li>✨ "Show me our top supporters and their contribution history"</li>
                  <li>📈 "Analyze this sales data: Q1: $100k, Q2: $120k, Q3: $95k, Q4: $140k"</li>
                  <li>🤖 "What are the latest developments in AI technology?"</li>
                </ul>
                
                <p><em>How can I assist you today?</em></p>
              </div>
            </div>
            
            <div className="message-agents">
              <span className="agents-label">Available Agents:</span>
              <div className="agents-badges">
                <span className="agent-badge bg-blue-100 text-blue-800">
                  <span className="agent-badge-icon">
                    <Database size={14} />
                  </span>
                  Data Processing
                </span>
                <span className="agent-badge bg-sky-100 text-sky-800">
                  <span className="agent-badge-icon">
                    <BookOpen size={14} />
                  </span>
                  Knowledge Assistant
                </span>
                <span className="agent-badge bg-violet-100 text-violet-800">
                  <span className="agent-badge-icon">
                    <Sparkles size={14} />
                  </span>
                  Supporters
                </span>
                <span className="agent-badge bg-purple-100 text-purple-800">
                  <span className="agent-badge-icon">
                    <Zap size={14} />
                  </span>
                  Coordinator
                </span>
              </div>
            </div>
          </div>
        </div>
      ) : (
        <>
          {renderedMessages}
          
          {isLoading && (
            <ChatMessage
              message={{
                id: 'typing',
                text: '',
                sender: 'assistant',
                timestamp: new Date().toLocaleTimeString()
              }}
              isTyping={true}
            />
          )}
        </>
      )}
    </div>
  );
});

interface ChatMessageData {
  id: string;
  text: string;
  sender: 'user' | 'assistant';
  timestamp: string;
  agents_used?: string[];
  metadata?: any;
}

interface ServerStatus {
  name: string;
  port: number;
  status: 'online' | 'offline' | 'checking';
  lastChecked: string;
}

const API_BASE_URL = 'http://localhost:8000';
const REMOTE_AGENTS = [
  { name: 'Data Processing Agent', port: 8001, endpoint: '/.well-known/agent.json', icon: 'Server' },
  { name: 'Knowledge Assistant Agent', port: 8002, endpoint: '/.well-known/agent.json', icon: 'Server' },
  { name: 'Supporters Agent', port: 8003, endpoint: '/.well-known/agent.json', icon: 'Server' },
  { name: 'Coordinator Agent', port: 8000, endpoint: '/.well-known/agent.json', icon: 'Server' },
];

function App() {
  const [messages, setMessages] = useState<ChatMessageData[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isConnected, setIsConnected] = useState(false);
  const [isSidebarOpen, setIsSidebarOpen] = useState(false);
  const [servers, setServers] = useState<ServerStatus[]>([]);
  const messagesEndRef = useRef<HTMLDivElement>(null);


  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  // Reset chat functionality
  const handleResetChat = () => {
    if (window.confirm('Are you sure you want to clear all messages? This action cannot be undone.')) {
      setMessages([]);
      setIsLoading(false);
    }
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const checkConnection = useCallback(async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/health`, { timeout: 5000 });
      if (response.data.status === 'healthy') {
        setIsConnected(true);
        return true;
      }
    } catch (error) {
      console.error('Health check failed:', error);
    }
    setIsConnected(false);
    return false;
  }, []);

  const fetchServerStatus = useCallback(async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/health`, { timeout: 5000 });
      if (response.data.a2a_agents) {
        const serverStatuses: ServerStatus[] = [];

        // Map the agent names from the health response to our display names
        const agentMapping = {
          'data_processing': 'Data Processing Agent',
          'knowledge_assistant': 'Knowledge Assistant Agent',
          'supporters': 'Supporters Agent',
          'coordinator': 'Coordinator Agent'
        };

        const portMapping = {
          'data_processing': 8001,
          'knowledge_assistant': 8002,
          'supporters': 8003,
          'coordinator': 8000
        };

        for (const [agentKey, status] of Object.entries(response.data.a2a_agents)) {
          const displayName = agentMapping[agentKey as keyof typeof agentMapping] || agentKey;
          const port = portMapping[agentKey as keyof typeof portMapping] || 0;

          serverStatuses.push({
            name: displayName,
            port: port,
            status: status === 'online' ? 'online' : 'offline',
            lastChecked: new Date().toLocaleTimeString()
          });
        }

        setServers(serverStatuses);
      }
    } catch (error) {
      console.error('Failed to fetch server status:', error);
      // Set all servers to offline if health check fails
      const serverStatuses: ServerStatus[] = REMOTE_AGENTS.map(agent => ({
        name: agent.name,
        port: agent.port,
        status: 'offline' as const,
        lastChecked: new Date().toLocaleTimeString()
      }));
      setServers(serverStatuses);
    }
  }, []);

  useEffect(() => {
    checkConnection();
    fetchServerStatus();
    
    const interval = setInterval(() => {
      checkConnection();
      fetchServerStatus();
    }, 10000);
    
    return () => clearInterval(interval);
  }, [checkConnection, fetchServerStatus]);

  const sendMessage = async (message: string) => {
    if (!message.trim() || isLoading || !isConnected) return;

    const userMessage: ChatMessageData = {
      id: Date.now().toString(),
      text: message,
      sender: 'user',
      timestamp: new Date().toLocaleTimeString()
    };

    setMessages(prev => [...prev, userMessage]);
    setIsLoading(true);

    try {
      const response = await axios.post(`${API_BASE_URL}/chat`, {
        message: message,
        user_id: 'user123',
        session_id: 'session123'
      });

      const assistantMessage: ChatMessageData = {
        id: (Date.now() + 1).toString(),
        text: response.data.response,
        sender: 'assistant',
        timestamp: new Date().toLocaleTimeString(),
        agents_used: response.data.agents_used,
        metadata: response.data.metadata
      };

      setMessages(prev => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      const errorMessage: ChatMessageData = {
        id: (Date.now() + 1).toString(),
        text: 'Sorry, I encountered an error processing your request. Please try again.',
        sender: 'assistant',
        timestamp: new Date().toLocaleTimeString()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className={`app ${isSidebarOpen ? 'sidebar-open' : ''}`}>
      {/* Sidebar */}
      <Sidebar
        isOpen={isSidebarOpen}
        onClose={() => setIsSidebarOpen(false)}
        servers={servers}
        onRefresh={fetchServerStatus}
      />

      {/* Main Chat Area */}
      <div className="main-content">
        {/* Header */}
        <Header
          isConnected={isConnected}
          onMenuClick={() => setIsSidebarOpen(!isSidebarOpen)}
          onResetChat={handleResetChat}
        />

        {/* Chat Container */}
        <div className="chat-container">
          {/* Welcome Screen / Messages */}
          <MessagesContainer messages={messages} isLoading={isLoading} />
          <div ref={messagesEndRef} />

          {/* Input Form */}
          <ChatInput
            onSendMessage={sendMessage}
            isConnected={isConnected}
            isLoading={isLoading}
          />
        </div>
      </div>
    </div>
  );
}

export default App;