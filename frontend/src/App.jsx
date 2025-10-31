import { useState, useEffect } from 'react';
import NetworkGraph from './components/NetworkGraph';
import ThreatDashboard from './components/ThreatDashboard';
import TrafficChart from './components/TrafficChart';
import PacketHeatmap from './components/PacketHeatmap';
import BlockedIPsList from './components/BlockedIPsList';
import GeoMap from './components/GeoMap';
import './App.css';

function App() {
  const [nodes, setNodes] = useState([]);
  const [packets, setPackets] = useState([]);
  const [threats, setThreats] = useState([]);
  const [connected, setConnected] = useState(false);
  const [stats, setStats] = useState([]);
  const [blockedIPs, setBlockedIPs] = useState([]);
  const [geoData, setGeoData] = useState([]);

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/ws/traffic');

    ws.onopen = () => {
      console.log('✅ Connected to CyberEye');
      setConnected(true);
    };

    ws.onmessage = (event) => {
      const message = JSON.parse(event.data);

      if (message.type === 'topology') {
        setNodes(message.data);
      } else if (message.type === 'packet') {
        setPackets(prev => [...prev.slice(-100), message.data]);
      } else if (message.type === 'threat') {
        setThreats(prev => [...prev, message.data]);
      } else if (message.type === 'stats') {
        setStats(prev => [...prev.slice(-50), message.data]);
      } else if (message.type === 'ip_blocked') {
        setBlockedIPs(prev => [...prev, message.data]);
      } else if (message.type === 'geo_update') {
        setGeoData(message.data);
      } else if (message.type === 'blocked') {
        console.log('🚫 Packet blocked:', message.data);
      }
    };

    ws.onclose = () => {
      console.log('❌ Disconnected from CyberEye');
      setConnected(false);
    };

    return () => ws.close();
  }, []);

  const generateReport = async () => {
    try {
      const response = await fetch('http://localhost:8000/report/generate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          threats: threats.slice(-20),
          stats: stats.slice(-20),
          blocked_ips: blockedIPs
        })
      });
      
      if (response.ok) {
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `cybereye-report-${new Date().toISOString()}.pdf`;
        a.click();
      }
    } catch (error) {
      console.error('Report generation failed:', error);
    }
  };

  return (
    <div className="App">
      <header>
        <h1>🔒 CyberEye</h1>
        <p>AI-Powered Intrusion Detection System</p>
        <div className="header-actions">
          <div className={`status ${connected ? 'connected' : 'disconnected'}`}>
            {connected ? '🟢 LIVE' : '🔴 OFFLINE'}
          </div>
          <button className="report-btn" onClick={generateReport}>
            📄 Generate Report
          </button>
        </div>
      </header>

      <div className="dashboard">
        <div className="left-panel">
          <NetworkGraph nodes={nodes} packets={packets} threats={threats} />
          <TrafficChart stats={stats} />
          <GeoMap geoData={geoData} />
        </div>
        
        <div className="right-panel">
          <ThreatDashboard threats={threats} packets={packets} />
          <PacketHeatmap packets={packets} />
          <BlockedIPsList blockedIPs={blockedIPs} />
        </div>
      </div>
    </div>
  );
}

export default App;