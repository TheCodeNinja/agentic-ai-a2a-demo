import React from 'react';
import { X } from 'lucide-react';

interface TableModalProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  data: any[];
  headers: string[];
  totalCount: number;
}

const TableModal: React.FC<TableModalProps> = ({
  isOpen,
  onClose,
  title,
  data,
  headers,
  totalCount
}) => {
  if (!isOpen) return null;

  const formatValue = (value: any): string => {
    if (Array.isArray(value)) {
      return value.join(', ');
    }
    return String(value);
  };

  return (
    <div className="table-modal-overlay" onClick={onClose}>
      <div className="table-modal" onClick={(e) => e.stopPropagation()}>
        <div className="table-modal-header">
          <h3 className="table-modal-title">{title}</h3>
          <div className="table-modal-actions">
            <span className="table-count">
              {totalCount} {totalCount === 1 ? 'supporter' : 'supporters'}
            </span>
            <button className="table-modal-close" onClick={onClose}>
              <X size={20} />
            </button>
          </div>
        </div>
        
        <div className="table-modal-content">
          <div className="table-container">
            <table className="table-modal-table">
              <thead>
                <tr>
                  {headers.map((header, index) => (
                    <th key={index} className="table-header">
                      {header.replace(/_/g, ' ').toUpperCase()}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {data.map((row, rowIndex) => (
                  <tr key={rowIndex} className="table-row">
                    {headers.map((header, colIndex) => (
                      <td key={colIndex} className="table-cell">
                        {formatValue(row[header])}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};

export default TableModal;

