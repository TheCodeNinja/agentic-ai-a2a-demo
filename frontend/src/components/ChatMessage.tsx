import React, { useState, useMemo, useCallback } from 'react';
import { Bot, User, Maximize2, AlertTriangle, WifiOff, Copy, Check } from 'lucide-react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import TableModal from './TableModal';

interface ChatMessageProps {
  message: {
    id: string;
    text: string;
    sender: 'user' | 'assistant';
    timestamp: string;
    agents_used?: string[];
    metadata?: any;
  };
  isTyping?: boolean;
}

const ChatMessage: React.FC<ChatMessageProps> = React.memo(({ message, isTyping = false }) => {
  const [isTableModalOpen, setIsTableModalOpen] = useState(false);
  const [tableData, setTableData] = useState<any[]>([]);
  const [tableHeaders, setTableHeaders] = useState<string[]>([]);
  const [tableTitle, setTableTitle] = useState('');
  const [isCopied, setIsCopied] = useState(false);

  // Copy to clipboard functionality
  const handleCopy = useCallback(async () => {
    try {
      await navigator.clipboard.writeText(message.text);
      setIsCopied(true);
      setTimeout(() => setIsCopied(false), 2000); // Reset after 2 seconds
    } catch (err) {
      console.error('Failed to copy text: ', err);
      // Fallback for older browsers
      const textArea = document.createElement('textarea');
      textArea.value = message.text;
      document.body.appendChild(textArea);
      textArea.select();
      document.execCommand('copy');
      document.body.removeChild(textArea);
      setIsCopied(true);
      setTimeout(() => setIsCopied(false), 2000);
    }
  }, [message.text]);

  // Removed unused functions to clean up warnings

  const getAgentDisplayName = (agent: string) => {
    const names = {
      'data_processing_agent': 'Data Processing Agent',
      'knowledge_assistant_agent': 'Knowledge Assistant Agent',
      'supporters_agent': 'Supporters Agent',
      'coordinator_agent': 'Coordinator Agent',
    };
    return names[agent as keyof typeof names] || agent;
  };

  const renderOfflineAgentWarning = useMemo(() => {
    if (message.metadata?.offline_agents && message.metadata.offline_agents.length > 0) {
      return (
        <div className="offline-agent-warning">
          <div className="warning-header">
            <WifiOff size={16} className="text-orange-500" />
            <span className="warning-title">Some agents are currently offline</span>
          </div>
          <div className="offline-agents-list">
            {message.metadata.offline_agents.map((agent: string, index: number) => (
              <div key={index} className="offline-agent-item">
                <AlertTriangle size={12} className="text-orange-500" />
                <span>{getAgentDisplayName(agent)}</span>
              </div>
            ))}
          </div>
        </div>
      );
    }
    return null;
  }, [message.metadata?.offline_agents]);

  const handleModalClose = () => {
    setIsTableModalOpen(false);
    setTableData([]);
    setTableHeaders([]);
    setTableTitle('');
  };

  // Memoized table parsing function to prevent re-computation on every render
  const parseTableFromText = useCallback((text: string) => {
    const lines = text.split('\n');
    let inTable = false;
    let headers: string[] = [];
    let data: any[] = [];
    let headerFound = false;
    
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i].trim();
      
      // Check if this line starts a table (has | characters)
      if (line.includes('|') && !line.startsWith('**') && !line.startsWith('-')) {
        if (!inTable) {
          // This is the header row
          headers = line.split('|')
            .map(cell => cell.trim())
            .filter(cell => cell.length > 0);
          inTable = true;
          headerFound = true;
          continue;
        } else if (headerFound) {
          // Skip the separator row (contains only |, -, and spaces)
          if (line.match(/^[|\-\s]+$/)) {
            continue;
          }
          
          // This is a data row
          const cells = line.split('|')
            .map(cell => cell.trim())
            .filter(cell => cell.length > 0);
          
          if (cells.length === headers.length) {
            const rowData: any = {};
            headers.forEach((header, index) => {
              rowData[header] = cells[index] || '';
            });
            data.push(rowData);
          }
        }
      } else if (inTable && !line.includes('|')) {
        // End of table
        break;
      }
    }
    
    return { headers, data };
  }, []);

  // Custom table component with zoom button and row limiting
  const TableComponent = useMemo(() => ({ children, ...props }: any) => {
    const handleTableClick = (event: React.MouseEvent) => {
      event.stopPropagation();
      
      // Debug: Log the message metadata to understand the structure
      console.log('Message metadata:', message.metadata);
      console.log('Message text:', message.text);
      
      // Try to parse table from message text first
      const { headers, data } = parseTableFromText(message.text);
      if (headers.length > 0 && data.length > 0) {
        console.log('Parsed table from text:', { headers, data });
        setTableHeaders(headers);
        setTableData(data);
        setTableTitle(`Table Data - All ${data.length} Records`);
        setIsTableModalOpen(true);
        return;
      }
      
      // Try to get full data from message metadata as fallback
      if (message.metadata) {
        // Check for supporters data
        if (message.metadata.data && message.metadata.data.supporters) {
          const supporters = message.metadata.data.supporters;
          if (supporters.length > 0) {
            const headers = ['ID', 'Name', 'Email', 'Tier', 'Total Contribution', 'Status', 'Join Date', 'Last Contribution'];
            const data = supporters.map((supporter: any) => ({
              'ID': supporter.id || '',
              'Name': supporter.name || '',
              'Email': supporter.email || '',
              'Tier': supporter.tier || '',
              'Total Contribution': `$${(supporter.total_contribution || 0).toFixed(2)}`,
              'Status': supporter.status || '',
              'Join Date': supporter.join_date || '',
              'Last Contribution': supporter.last_contribution || ''
            }));
            
            setTableHeaders(headers);
            setTableData(data);
            setTableTitle(`Supporter Details - All ${supporters.length} Supporters`);
            setIsTableModalOpen(true);
            return;
          }
        }
        
        // Check for alternative supporters data structure
        if (message.metadata.supporters) {
          const supporters = message.metadata.supporters;
          if (supporters.length > 0) {
            const headers = ['ID', 'Name', 'Email', 'Tier', 'Total Contribution', 'Status', 'Join Date', 'Last Contribution'];
            const data = supporters.map((supporter: any) => ({
              'ID': supporter.id || '',
              'Name': supporter.name || '',
              'Email': supporter.email || '',
              'Tier': supporter.tier || '',
              'Total Contribution': `$${(supporter.total_contribution || 0).toFixed(2)}`,
              'Status': supporter.status || '',
              'Join Date': supporter.join_date || '',
              'Last Contribution': supporter.last_contribution || ''
            }));
            
            setTableHeaders(headers);
            setTableData(data);
            setTableTitle(`Supporter Details - All ${supporters.length} Supporters`);
            setIsTableModalOpen(true);
            return;
          }
        }
        
        // Check for any other table data in metadata
        if (message.metadata.data) {
          console.log('Found metadata.data:', message.metadata.data);
          const dataKeys = Object.keys(message.metadata.data);
          console.log('Data keys:', dataKeys);
          
          for (const key of dataKeys) {
            const dataArray = message.metadata.data[key];
            console.log(`Checking key "${key}":`, dataArray);
            
            if (Array.isArray(dataArray) && dataArray.length > 0) {
              // Check if it looks like table data (array of objects)
              const firstItem = dataArray[0];
              console.log(`First item of "${key}":`, firstItem);
              
              if (typeof firstItem === 'object' && firstItem !== null) {
                const headers = Object.keys(firstItem);
                console.log(`Headers for "${key}":`, headers);
                
                const data = dataArray.map((item: any) => {
                  const rowData: any = {};
                  headers.forEach(header => {
                    rowData[header] = item[header] || '';
                  });
                  return rowData;
                });
                
                console.log(`Processed data for "${key}":`, data);
                
                setTableHeaders(headers);
                setTableData(data);
                setTableTitle(`${key} - All ${dataArray.length} Records`);
                setIsTableModalOpen(true);
                return;
              }
            }
          }
        }
        
        // Check for any other structure in metadata
        console.log('Checking all metadata keys:', Object.keys(message.metadata));
        for (const key of Object.keys(message.metadata)) {
          const value = message.metadata[key];
          console.log(`Metadata key "${key}":`, value);
          
          if (Array.isArray(value) && value.length > 0) {
            const firstItem = value[0];
            if (typeof firstItem === 'object' && firstItem !== null) {
              console.log(`Found array data in key "${key}":`, value);
              const headers = Object.keys(firstItem);
              const data = value.map((item: any) => {
                const rowData: any = {};
                headers.forEach(header => {
                  rowData[header] = item[header] || '';
                });
                return rowData;
              });
              
              setTableHeaders(headers);
              setTableData(data);
              setTableTitle(`${key} - All ${value.length} Records`);
              setIsTableModalOpen(true);
              return;
            }
          }
        }
      }
      
      // Fallback: Extract from limited table (this will only show 10 rows)
      const table = event.currentTarget.closest('.table-container')?.querySelector('table');
      if (table) {
        const headers = Array.from(table.querySelectorAll('th')).map(th => th.textContent || '');
        const rows = Array.from(table.querySelectorAll('tbody tr'));
        
        const data = rows.map(row => {
          const cells = Array.from(row.querySelectorAll('td'));
          const rowData: any = {};
          headers.forEach((header, index) => {
            rowData[header] = cells[index]?.textContent || '';
          });
          return rowData;
        });

        setTableHeaders(headers);
        setTableData(data);
        setTableTitle('Table Data - Limited View (10 rows)');
        setIsTableModalOpen(true);
      }
    };

    // Clone the children and limit table rows to 10
    const limitedChildren = React.Children.map(children, (child) => {
      if (child && typeof child === 'object' && child.type === 'tbody') {
        const tbodyRows = React.Children.toArray(child.props.children);
        const limitedRows = tbodyRows.slice(0, 10);
        
        return React.cloneElement(child, {
          children: limitedRows
        });
      }
      return child;
    });

    return (
      <div className="table-container">
        <div className="table-scroll-wrapper">
          <table {...props}>{limitedChildren}</table>
        </div>
        <button 
          className="table-zoom-button" 
          onClick={handleTableClick}
          title="View full table"
        >
          <Maximize2 size={16} />
        </button>
      </div>
    );
  }, [message, parseTableFromText]);

  return (
    <div className={`message ${message.sender}`}>
      <div className="message-avatar">
        {message.sender === 'user' ? (
          <User size={20} />
        ) : (
          <Bot size={20} />
        )}
      </div>
      
      <div className="message-content">
        <div className="message-header">
          <span className="message-sender">
            {message.sender === 'user' ? 'You' : 'AI Assistant'}
          </span>
          <div className="message-header-actions">
            <span className="message-time">{message.timestamp}</span>
            {!isTyping && (
              <button 
                className="copy-button"
                onClick={handleCopy}
                title={isCopied ? 'Copied!' : 'Copy message'}
              >
                {isCopied ? <Check size={14} /> : <Copy size={14} />}
              </button>
            )}
          </div>
        </div>
        
        <div className={`message-bubble ${isTyping ? 'typing-bubble' : ''}`}>
          {isTyping ? (
            <div className="typing-indicator">
              <div className="typing-dots">
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
                <div className="typing-dot"></div>
              </div>
              <span>AI is thinking...</span>
            </div>
          ) : (
            <div className="message-body">
              {renderOfflineAgentWarning}
              <ReactMarkdown 
                remarkPlugins={[remarkGfm]}
                components={{
                  table: TableComponent
                }}
              >
                {message.text}
              </ReactMarkdown>
            </div>
          )}
        </div>
        
        
      </div>
      
      <TableModal
        isOpen={isTableModalOpen}
        onClose={handleModalClose}
        title={tableTitle}
        data={tableData}
        headers={tableHeaders}
        totalCount={tableData.length}
      />
    </div>
  );
});

export default ChatMessage;
