import React, { useState, useRef, useEffect } from 'react';
import { Send, AlertCircle } from 'lucide-react';

interface ChatInputProps {
  onSendMessage: (message: string) => void;
  isConnected: boolean;
  isLoading: boolean;
}

const ChatInput: React.FC<ChatInputProps> = ({ onSendMessage, isConnected, isLoading }) => {
  const [message, setMessage] = useState('');
  const textareaRef = useRef<HTMLTextAreaElement>(null);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (message.trim() && !isLoading && isConnected) {
      onSendMessage(message.trim());
      setMessage('');
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSubmit(e);
    }
  };

  const adjustTextareaHeight = () => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = `${textareaRef.current.scrollHeight}px`;
    }
  };

  useEffect(() => {
    adjustTextareaHeight();
  }, [message]);

  return (
    <form onSubmit={handleSubmit} className="input-form">
      <div className="input-container">
        <textarea
          ref={textareaRef}
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder={
            isConnected
              ? "Ask me anything about data analysis, research, or complex questions..."
              : "Connection lost. Please check the backend services."
          }
          disabled={!isConnected || isLoading}
          className="message-input"
          rows={1}
        />
        <button
          type="submit"
          disabled={!message.trim() || !isConnected || isLoading}
          className="send-btn"
          title="Send message (Enter)"
        >
          <Send size={10} />
        </button>
      </div>
      
      {!isConnected && (
        <div className="connection-warning">
          <AlertCircle size={12} />
          <span>Connection to AI agents lost. Please check the backend services.</span>
        </div>
      )}
      
      {/* <div className="input-footer">
        <span className="input-hint">
          Press <strong>Enter</strong> to send • <strong>Shift+Enter</strong> for new line • <strong>Ctrl+Enter</strong> for quick send
        </span>
      </div> */}
    </form>
  );
};

export default ChatInput;
