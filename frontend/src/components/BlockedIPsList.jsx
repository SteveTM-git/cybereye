import { useState, useEffect } from 'react';

const BlockedIPsList = ({ blockedIPs }) => {
  return (
    <div className="blocked-ips-list">
      <h3>🚫 Auto-Blocked IPs</h3>
      <div className="blocked-list">
        {blockedIPs.length === 0 ? (
          <p className="no-blocks">No IPs blocked yet</p>
        ) : (
          blockedIPs.slice(-5).reverse().map((blocked, idx) => (
            <div key={idx} className="blocked-item">
              <div className="blocked-ip">{blocked.ip}</div>
              <div className="blocked-reason">{blocked.reason}</div>
              <div className="blocked-count">{blocked.threat_count} threats</div>
              <div className="blocked-time">
                {new Date(blocked.blocked_at).toLocaleTimeString()}
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

export default BlockedIPsList;