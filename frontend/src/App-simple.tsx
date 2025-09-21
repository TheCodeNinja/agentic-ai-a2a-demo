import React from 'react';
import './App.css';

function App() {
  return (
    <div className="app">
      <div className="header">
        <div className="header-content">
          <h1>Multi-Agent AI Assistant</h1>
          <div className="connection-status">
            <div className="status-indicator connected"></div>
            <span>Connected</span>
          </div>
        </div>
      </div>

      <div className="chat-container">
        <div className="messages-container">
          <div className="message bot">
            <div className="message-avatar">
              🤖
            </div>
            <div className="message-content">
              <div className="message-text">
                Hello! I'm your AI coordinator assistant. I can help you with data analysis, research, and knowledge queries. How can I assist you today?
              </div>
            </div>
          </div>
        </div>

        <div className="input-form">
          <div className="input-container">
            <input
              type="text"
              placeholder="Ask me anything about data analysis or research..."
              className="message-input"
            />
            <button className="send-button">
              Send
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;

