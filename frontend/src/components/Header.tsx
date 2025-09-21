import React from 'react';
import { Menu, Bot, Wifi, WifiOff, RotateCcw } from 'lucide-react';

interface HeaderProps {
  isConnected: boolean;
  onMenuClick: () => void;
  onResetChat: () => void;
}

const Header: React.FC<HeaderProps> = ({ isConnected, onMenuClick, onResetChat }) => {
  return (
    <div className="header">
      <div className="header-left">
        <button
          onClick={onMenuClick}
          className="menu-btn"
          title="Toggle Server List"
        >
          <Menu size={22} />
        </button>
        <div className="header-title">
          <div className="header-icon">
            <Bot size={28} />
          </div>
          <div className="header-text">
            <h1>Multi-Agent AI Assistant</h1>
            <p className="header-subtitle">Powered by distributed AI agents</p>
          </div>
        </div>
      </div>

      <div className="header-right">
        <button
          onClick={onResetChat}
          className="reset-btn"
          title="Clear all messages and reset chat"
        >
          <RotateCcw size={18} />
        </button>
        <div className={`connection-status ${isConnected ? 'connected' : 'disconnected'}`}>
          <div className="connection-indicator"></div>
          {isConnected ? (
            <>
              <Wifi size={16} />
              <span>Online</span>
            </>
          ) : (
            <>
              <WifiOff size={16} />
              <span>Offline</span>
            </>
          )}
        </div>
      </div>
    </div>
  );
};

export default Header;
