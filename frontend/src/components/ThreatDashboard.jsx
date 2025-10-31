import { useState, useEffect } from 'react';

const ThreatDashboard = ({ threats, packets }) => {
  const [threatLevel, setThreatLevel] = useState(0);
  const [stats, setStats] = useState({
    totalPackets: 0,
    maliciousPackets: 0,
    portScans: 0,
    ddosAttempts: 0,
    sqlInjections: 0
  });

  useEffect(() => {
    // Calculate threat level (0-100)
    const recentThreats = threats.slice(-10);
    const level = Math.min(100, (recentThreats.length / 10) * 100);
    setThreatLevel(level);

    // Update stats
    const malicious = packets.filter(p => p.is_malicious).length;
    setStats({
      totalPackets: packets.length,
      maliciousPackets: malicious,
      portScans: threats.filter(t => t.threat_type === 'port_scan').length,
      ddosAttempts: threats.filter(t => t.threat_type === 'ddos').length,
      sqlInjections: threats.filter(t => t.threat_type === 'sql_injection').length
    });
  }, [threats, packets]);

  const getThreatColor = () => {
    if (threatLevel < 30) return '#00ff41';
    if (threatLevel < 70) return '#ffa500';
    return '#ff0000';
  };

  return (
    <div className="threat-dashboard">
      <div className="threat-meter">
        <h2>🎯 Threat Level</h2>
        <div className="meter">
          <div
            className="meter-fill"
            style={{
              width: `${threatLevel}%`,
              backgroundColor: getThreatColor()
            }}
          ></div>
        </div>
        <p style={{ color: getThreatColor(), fontSize: '24px', fontWeight: 'bold' }}>
          {threatLevel.toFixed(0)}%
        </p>
      </div>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>📦 Total Packets</h3>
          <p>{stats.totalPackets}</p>
        </div>
        <div className="stat-card danger">
          <h3>⚠️ Malicious</h3>
          <p>{stats.maliciousPackets}</p>
        </div>
        <div className="stat-card">
          <h3>🔍 Port Scans</h3>
          <p>{stats.portScans}</p>
        </div>
        <div className="stat-card">
          <h3>💥 DDoS Attempts</h3>
          <p>{stats.ddosAttempts}</p>
        </div>
        <div className="stat-card">
          <h3>💉 SQL Injections</h3>
          <p>{stats.sqlInjections}</p>
        </div>
      </div>

      <div className="threat-log">
        <h3>🚨 Recent Threats</h3>
        <div className="log-container">
          {threats.slice(-5).reverse().map((threat, idx) => (
            <div key={idx} className="threat-item">
              <span className="threat-type">{threat.threat_type.toUpperCase()}</span>
              <span className="threat-source">{threat.source_ip} → {threat.target_ip}</span>
              <span className="threat-confidence">{(threat.confidence * 100).toFixed(0)}%</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

export default ThreatDashboard;