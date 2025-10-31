import random
import time
from datetime import datetime
from typing import List
import string
from app.models import NetworkNode, Packet, TrafficType

class NetworkSimulator:
    def __init__(self):
        self.nodes = self._initialize_network()
        self.attack_probability = 0.15  # 15% chance of attack traffic
        
    def _initialize_network(self) -> List[NetworkNode]:
        """Create a simulated network topology"""
        return [
            NetworkNode(id="server_1", ip="192.168.1.10", type="server"),
            NetworkNode(id="server_2", ip="192.168.1.11", type="server"),
            NetworkNode(id="router_1", ip="192.168.1.1", type="router"),
            NetworkNode(id="client_1", ip="192.168.1.100", type="client"),
            NetworkNode(id="client_2", ip="192.168.1.101", type="client"),
            NetworkNode(id="client_3", ip="192.168.1.102", type="client"),
        ]
    
    def generate_packet(self) -> Packet:
        """Generate a random network packet"""
        source = random.choice(self.nodes)
        dest = random.choice([n for n in self.nodes if n.id != source.id])
        
        # Decide if this is malicious traffic
        is_attack = random.random() < self.attack_probability
        
        if is_attack:
            return self._generate_attack_packet(source, dest)
        else:
            return self._generate_normal_packet(source, dest)
    
    def _generate_normal_packet(self, source: NetworkNode, dest: NetworkNode) -> Packet:
        """Generate normal traffic"""
        protocols = ["TCP", "UDP", "HTTP", "HTTPS"]
        common_ports = [80, 443, 22, 3306, 5432]
        
        return Packet(
            id=self._generate_id(),
            source_ip=source.ip,
            dest_ip=dest.ip,
            source_port=random.randint(1024, 65535),
            dest_port=random.choice(common_ports),
            protocol=random.choice(protocols),
            size=random.randint(64, 1500),
            timestamp=datetime.now(),
            traffic_type=TrafficType.NORMAL,
            is_malicious=False
        )
    
    def _generate_attack_packet(self, source: NetworkNode, dest: NetworkNode) -> Packet:
        """Generate malicious traffic"""
        attack_type = random.choice([
            TrafficType.PORT_SCAN,
            TrafficType.DDOS,
            TrafficType.SQL_INJECTION
        ])
        
        if attack_type == TrafficType.PORT_SCAN:
            # Port scans hit sequential ports rapidly
            return Packet(
                id=self._generate_id(),
                source_ip=source.ip,
                dest_ip=dest.ip,
                source_port=random.randint(1024, 65535),
                dest_port=random.randint(1, 1024),  # Scanning low ports
                protocol="TCP",
                size=random.randint(40, 100),
                timestamp=datetime.now(),
                traffic_type=attack_type,
                is_malicious=True
            )
        
        elif attack_type == TrafficType.DDOS:
            # DDoS sends large volumes to same port
            return Packet(
                id=self._generate_id(),
                source_ip=source.ip,
                dest_ip=dest.ip,
                source_port=random.randint(1024, 65535),
                dest_port=80,  # Common target
                protocol="TCP",
                size=random.randint(1000, 1500),  # Large packets
                timestamp=datetime.now(),
                traffic_type=attack_type,
                is_malicious=True
            )
        
        else:  # SQL_INJECTION
            return Packet(
                id=self._generate_id(),
                source_ip=source.ip,
                dest_ip=dest.ip,
                source_port=random.randint(1024, 65535),
                dest_port=3306,  # MySQL port
                protocol="TCP",
                size=random.randint(200, 800),
                timestamp=datetime.now(),
                traffic_type=attack_type,
                is_malicious=True
            )
    
    def _generate_id(self) -> str:
        """Generate unique packet ID"""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=12))
    
    def get_network_topology(self) -> List[NetworkNode]:
        """Return current network nodes"""
        return self.nodes