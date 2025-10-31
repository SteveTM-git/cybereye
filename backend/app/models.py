from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

class TrafficType(str, Enum):
    NORMAL = "normal"
    PORT_SCAN = "port_scan"
    DDOS = "ddos"
    SQL_INJECTION = "sql_injection"

class NetworkNode(BaseModel):
    id: str
    ip: str
    type: str  # "server", "router", "client"
    status: str = "normal"

class Packet(BaseModel):
    id: str
    source_ip: str
    dest_ip: str
    source_port: int
    dest_port: int
    protocol: str
    size: int
    timestamp: datetime
    traffic_type: TrafficType
    is_malicious: bool = False

class ThreatAlert(BaseModel):
    id: str
    threat_type: TrafficType
    confidence: float
    source_ip: str
    target_ip: str
    timestamp: datetime
    details: str

class TrafficStats(BaseModel):
    timestamp: datetime
    total_packets: int
    malicious_packets: int
    threat_level: float

class GeoLocation(BaseModel):
    ip: str
    latitude: float
    longitude: float
    country: str
    city: str

class BlockedIP(BaseModel):
    ip: str
    reason: str
    blocked_at: datetime
    threat_count: int