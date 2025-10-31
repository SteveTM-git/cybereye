import { useEffect, useRef } from 'react';

const GeoMap = ({ geoData }) => {
  const canvasRef = useRef(null);

  useEffect(() => {
    if (!canvasRef.current || !geoData || geoData.length === 0) return;

    const canvas = canvasRef.current;
    const ctx = canvas.getContext('2d');
    
    // Clear canvas
    ctx.fillStyle = '#0a0e27';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    
    // Draw world map outline (simplified)
    ctx.strokeStyle = '#1e3a5f';
    ctx.lineWidth = 1;
    ctx.strokeRect(0, 0, canvas.width, canvas.height);
    
    // Plot attack sources
    geoData.forEach(location => {
      const x = ((location.longitude + 180) / 360) * canvas.width;
      const y = ((90 - location.latitude) / 180) * canvas.height;
      
      // Draw pulsing circle
      ctx.beginPath();
      ctx.arc(x, y, 5, 0, 2 * Math.PI);
      ctx.fillStyle = '#ff0000';
      ctx.fill();
      
      // Draw glow
      ctx.beginPath();
      ctx.arc(x, y, 10, 0, 2 * Math.PI);
      ctx.strokeStyle = 'rgba(255, 0, 0, 0.5)';
      ctx.lineWidth = 2;
      ctx.stroke();
      
      // Country label
      ctx.fillStyle = '#fff';
      ctx.font = '10px Arial';
      ctx.fillText(location.country, x + 12, y);
    });
    
  }, [geoData]);

  return (
    <div className="geo-map">
      <h3>🌍 Attack Source Locations</h3>
      <canvas ref={canvasRef} width={600} height={300} />
    </div>
  );
};

export default GeoMap;