import { useEffect, useState } from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const TrafficChart = ({ stats }) => {
  const [chartData, setChartData] = useState([]);

  useEffect(() => {
    if (stats && stats.length > 0) {
      const formattedData = stats.slice(-20).map((stat, idx) => ({
        time: idx,
        total: stat.total_packets,
        malicious: stat.malicious_packets,
        threatLevel: stat.threat_level
      }));
      setChartData(formattedData);
    }
  }, [stats]);

  return (
    <div className="traffic-chart">
      <h3>📈 Traffic Analysis Over Time</h3>
      <ResponsiveContainer width="100%" height={250}>
        <LineChart data={chartData}>
          <CartesianGrid strokeDasharray="3 3" stroke="#2a3f5f" />
          <XAxis dataKey="time" stroke="#888" />
          <YAxis stroke="#888" />
          <Tooltip
            contentStyle={{ background: '#1e2844', border: 'none', borderRadius: '8px' }}
          />
          <Legend />
          <Line type="monotone" dataKey="total" stroke="#00bfff" strokeWidth={2} name="Total Packets" />
          <Line type="monotone" dataKey="malicious" stroke="#ff0000" strokeWidth={2} name="Malicious" />
          <Line type="monotone" dataKey="threatLevel" stroke="#ffa500" strokeWidth={2} name="Threat %" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};

export default TrafficChart;