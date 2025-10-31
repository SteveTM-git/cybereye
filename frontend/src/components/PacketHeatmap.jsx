import { useEffect, useState } from 'react';

const PacketHeatmap = ({ packets }) => {
  const [heatmapData, setHeatmapData] = useState({});

  useEffect(() => {
    const portActivity = {};
    
    packets.slice(-50).forEach(packet => {
      const port = packet.dest_port;
      if (!portActivity[port]) {
        portActivity[port] = { normal: 0, malicious: 0 };
      }
      
      if (packet.is_malicious) {
        portActivity[port].malicious++;
      } else {
        portActivity[port].normal++;
      }
    });
    
    setHeatmapData(portActivity);
  }, [packets]);

  const topPorts = Object.entries(heatmapData)
    .sort((a, b) => (b[1].normal + b[1].malicious) - (a[1].normal + a[1].malicious))
    .slice(0, 10);

  return (
    <div className="packet-heatmap">
      <h3>🔥 Port Activity Heatmap</h3>
      <div className="heatmap-grid">
        {topPorts.map(([port, data]) => {
          const total = data.normal + data.malicious;
          const maliciousPercent = (data.malicious / total) * 100;
          
          return (
            <div key={port} className="heatmap-item">
              <div className="port-label">Port {port}</div>
              <div className="heatmap-bar">
                <div
                  className="heatmap-fill"
                  style={{
                    width: `${(total / 20) * 100}%`,
                    background: maliciousPercent > 50 
                      ? '#ff0000' 
                      : maliciousPercent > 20 
                      ? '#ffa500' 
                      : '#00ff41'
                  }}
                ></div>
              </div>
              <div className="heatmap-count">{total} packets</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default PacketHeatmap;