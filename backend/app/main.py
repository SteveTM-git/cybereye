from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import asyncio
import json
from datetime import datetime
from typing import List
from app.network_simulator import NetworkSimulator
from app.ml_detector import ThreatDetector
from app.security_manager import SecurityManager
from app.models import Packet, ThreatAlert, NetworkNode, TrafficStats
from fastapi.responses import StreamingResponse
from app.report_generator import ReportGenerator
import random

app = FastAPI(title="CyberEye API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
simulator = NetworkSimulator()
detector = ThreatDetector()
security_manager = SecurityManager()
traffic_stats_history: List[TrafficStats] = []
report_gen = ReportGenerator()

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

@app.get("/")
async def root():
    return {"message": "🔒 CyberEye API - AI-Powered Intrusion Detection"}

@app.get("/network/topology")
async def get_topology():
    """Get network topology"""
    return {"nodes": simulator.get_network_topology()}

@app.get("/security/blocked-ips")
async def get_blocked_ips():
    """Get list of blocked IPs"""
    return {"blocked_ips": [ip.model_dump() for ip in security_manager.get_blocked_ips()]}

@app.post("/security/unblock/{ip}")
async def unblock_ip(ip: str):
    """Unblock an IP address"""
    security_manager.unblock_ip(ip)
    return {"message": f"IP {ip} unblocked", "success": True}

@app.get("/stats/history")
async def get_stats_history():
    """Get traffic statistics history"""
    return {"stats": [stat.model_dump(mode='json') for stat in traffic_stats_history[-50:]]}

@app.post("/report/generate")
async def generate_report(data: dict):
    """Generate PDF security report"""
    try:
        # Convert dict data back to models
        threats = [ThreatAlert(**t) for t in data.get('threats', [])]
        stats = [TrafficStats(**s) for s in data.get('stats', [])]
        blocked_ips = security_manager.get_blocked_ips()
        
        # Generate PDF
        pdf_buffer = report_gen.generate_pdf_report(threats, stats, blocked_ips)
        
        return StreamingResponse(
            pdf_buffer,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=cybereye-report-{datetime.now().strftime('%Y%m%d-%H%M%S')}.pdf"}
        )
    except Exception as e:
        return {"error": str(e)}

@app.websocket("/ws/traffic")
async def websocket_endpoint(websocket: WebSocket):
    """WebSocket for real-time traffic monitoring"""
    await manager.connect(websocket)
    
    total_packets = 0
    malicious_count = 0
    threat_count = 0
    
    try:
        # Send initial network topology
        await websocket.send_json({
            "type": "topology",
            "data": [node.model_dump() for node in simulator.get_network_topology()]
        })
        
        # Continuous packet generation
        while True:
            # Generate packet
            packet = simulator.generate_packet()
            total_packets += 1
            
            # Check if source IP is blocked
            if security_manager.is_blocked(packet.source_ip):
                await websocket.send_json({
                    "type": "blocked",
                    "data": {
                        "ip": packet.source_ip,
                        "message": "Packet dropped - IP blocked"
                    }
                })
                await asyncio.sleep(0.5)
                continue
            
            # Send packet to frontend
            await websocket.send_json({
                "type": "packet",
                "data": packet.model_dump(mode='json')
            })
            
            if packet.is_malicious:
                malicious_count += 1
            
            # Check for threats
            threat = detector.predict_threat(packet)
            
            if threat:
                threat_count += 1
                
                # Record threat and check if IP should be blocked
                was_blocked = security_manager.record_threat(threat)
                
                await websocket.send_json({
                    "type": "threat",
                    "data": threat.model_dump(mode='json')
                })
                
                # Notify if IP was blocked
                if was_blocked:
                    await websocket.send_json({
                        "type": "ip_blocked",
                        "data": {
                            "ip": threat.source_ip,
                            "reason": threat.threat_type.value,
                            "timestamp": datetime.now().isoformat()
                        }
                    })
            
            # Send traffic stats periodically
            if total_packets % 10 == 0:
                threat_level = min(100, (threat_count / max(total_packets, 1)) * 300)
                
                stats = TrafficStats(
                    timestamp=datetime.now(),
                    total_packets=total_packets,
                    malicious_packets=malicious_count,
                    threat_level=threat_level
                )
                
                traffic_stats_history.append(stats)
                
                await websocket.send_json({
                    "type": "stats",
                    "data": stats.model_dump(mode='json')
                })
                
                # Send geo data for threats
                if threat_count > 0:
                    geo_data = {
                        "type": "geo_update",
                        "data": [
                            {
                                "ip": blocked.ip,
                                "latitude": random.uniform(-60, 60),
                                "longitude": random.uniform(-180, 180),
                                "country": random.choice(["US", "CN", "RU", "BR", "IN", "DE"]),
                                "city": "Unknown"
                            }
                            for blocked in security_manager.get_blocked_ips()
                        ]
                    }
                    await websocket.send_json(geo_data)
            
            # Simulate network delay
            await asyncio.sleep(0.5)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        print("Client disconnected")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)