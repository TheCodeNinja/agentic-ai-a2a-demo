import React, { useMemo } from 'react';
import { Server, X, RefreshCw, Activity, Wifi, WifiOff, AlertCircle, Cpu, Users, CheckCircle, Clock, Zap } from 'lucide-react';
import './Sidebar.css';

interface ServerStatus {
  name: string;
  port: number;
  status: 'online' | 'offline' | 'checking';
  lastChecked: string;
}

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
  servers: ServerStatus[];
  onRefresh: () => void;
}

const Sidebar: React.FC<SidebarProps> = ({ isOpen, onClose, servers, onRefresh }) => {

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'online': return <Activity size={14} className="text-green-500" />;
      case 'offline': return <WifiOff size={14} className="text-red-500" />;
      case 'checking': return <AlertCircle size={14} className="text-yellow-500 animate-pulse" />;
      default: return <Wifi size={14} className="text-gray-500" />;
    }
  };

  const getStatusClass = (status: string) => {
    switch (status) {
      case 'online': return 'online';
      case 'offline': return 'offline';
      case 'checking': return 'checking';
      default: return '';
    }
  };

  const getAgentTypeClass = (name: string, index: number) => {
    if (name.includes('Data Processing')) return 'data-processing';
    if (name.includes('Knowledge Assistant')) return 'knowledge-assistant';
    if (name.includes('Supporters')) return 'supporters';
    if (name.includes('Coordinator')) return 'coordinator';
    if (name.includes('Remote Agent')) return 'remote-agent';
    
    // For other agents, cycle through additional color variants
    const colorVariants = ['agent-1', 'agent-2', 'agent-3', 'agent-4'];
    return colorVariants[index % colorVariants.length];
  };

  // Memoize server list rendering to prevent unnecessary re-renders
  const renderedServers = useMemo(() => 
    servers.map((server, index) => (
      <div key={index} className={`server-item ${getAgentTypeClass(server.name, index)}`}>
        <div className="server-info">
          <div className="server-details">
            <div className="server-name">{server.name}</div>
            <div className="server-port">Port: {server.port}</div>
            <div className="server-last-checked">
              Last checked: {server.lastChecked}
            </div>
            <div className={`server-status ${getStatusClass(server.status)}`}>
              <span className="status-indicator">
                {getStatusIcon(server.status)}
              </span>
              <span className="status-text">{server.status.toUpperCase()}</span>
            </div>
          </div>
        </div>
      </div>
    )), [servers]
  );

  return (
    <div className={`sidebar ${isOpen ? 'open' : ''}`}>
      <div className="sidebar-header">
        <div className="sidebar-title-section">
          <Server size={20} />
          <h3 className="sidebar-title">Remote Servers</h3>
        </div>
        <div className="sidebar-actions">
          <button
            onClick={onRefresh}
            className="refresh-btn"
            title="Refresh Status"
          >
            <RefreshCw size={16} />
          </button>
          <button
            onClick={onClose}
            className="close-btn"
            title="Close Sidebar"
          >
            <X size={16} />
          </button>
        </div>
      </div>

      <div className="sidebar-content">
        <div className="server-list">
          {renderedServers}
        </div>

        <div className="sidebar-footer">
          <div className="footer-header">
            <div className="footer-title">
              <Zap size={16} />
              <span>System Status</span>
            </div>
            <div className="footer-badge">
              <CheckCircle size={12} />
              <span>Active</span>
            </div>
          </div>
          
          <div className="connection-info">
            <div className="info-card">
              <div className="info-icon protocol-icon">
                <Cpu size={12} />
              </div>
              <div className="info-content">
                <span className="info-label">Protocol</span>
                <span className="info-value">A2A v0.2.6</span>
              </div>
            </div>
            
            <div className="info-card">
              <div className="info-icon agents-icon">
                <Users size={12} />
              </div>
              <div className="info-content">
                <span className="info-label">Total Agents</span>
                <span className="info-value">{servers.length}</span>
              </div>
            </div>
            
            <div className="info-card">
              <div className="info-icon online-icon">
                <Activity size={12} />
              </div>
              <div className="info-content">
                <span className="info-label">Online</span>
                <span className="info-value online-count">
                  {servers.filter(s => s.status === 'online').length}
                </span>
              </div>
            </div>
            
            <div className="info-card">
              <div className="info-icon time-icon">
                <Clock size={12} />
              </div>
              <div className="info-content">
                <span className="info-label">Last Update</span>
                <span className="info-value">{new Date().toLocaleTimeString()}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Sidebar;
