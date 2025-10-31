from typing import Dict, List, Set
from datetime import datetime, timedelta
from app.models import BlockedIP, ThreatAlert
import string
import random

class SecurityManager:
    def __init__(self):
        self.blocked_ips: Set[str] = set()
        self.threat_history: Dict[str, List[datetime]] = {}
        self.blocked_ip_details: List[BlockedIP] = []
        
        # Configuration
        self.THREAT_THRESHOLD = 3  # Block after 3 threats
        self.TIME_WINDOW = timedelta(minutes=5)  # Within 5 minutes
        
    def record_threat(self, threat: ThreatAlert) -> bool:
        """Record a threat and check if IP should be blocked"""
        ip = threat.source_ip
        current_time = datetime.now()
        
        # Initialize threat history for this IP
        if ip not in self.threat_history:
            self.threat_history[ip] = []
        
        # Add current threat
        self.threat_history[ip].append(current_time)
        
        # Clean old threats outside time window
        self.threat_history[ip] = [
            t for t in self.threat_history[ip]
            if current_time - t < self.TIME_WINDOW
        ]
        
        # Check if threshold exceeded
        if len(self.threat_history[ip]) >= self.THREAT_THRESHOLD:
            if ip not in self.blocked_ips:
                self._block_ip(ip, threat.threat_type.value)
                return True
        
        return False
    
    def _block_ip(self, ip: str, reason: str):
        """Block an IP address"""
        self.blocked_ips.add(ip)
        
        blocked_ip = BlockedIP(
            ip=ip,
            reason=f"Multiple {reason} attacks detected",
            blocked_at=datetime.now(),
            threat_count=len(self.threat_history.get(ip, []))
        )
        
        self.blocked_ip_details.append(blocked_ip)
        print(f"🚫 BLOCKED IP: {ip} - Reason: {blocked_ip.reason}")
    
    def is_blocked(self, ip: str) -> bool:
        """Check if an IP is blocked"""
        return ip in self.blocked_ips
    
    def get_blocked_ips(self) -> List[BlockedIP]:
        """Get all blocked IPs"""
        return self.blocked_ip_details
    
    def unblock_ip(self, ip: str):
        """Unblock an IP address"""
        if ip in self.blocked_ips:
            self.blocked_ips.remove(ip)
            self.blocked_ip_details = [
                b for b in self.blocked_ip_details if b.ip != ip
            ]
            print(f"✅ UNBLOCKED IP: {ip}")