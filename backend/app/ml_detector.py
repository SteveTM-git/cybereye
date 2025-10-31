import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
from typing import List, Tuple
from app.models import Packet, ThreatAlert, TrafficType
from datetime import datetime
import string
import random

class ThreatDetector:
    def __init__(self):
        self.model = None
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        self._train_model()
    
    def _train_model(self):
        """Train the ML model on synthetic data"""
        # Generate training data
        X_train, y_train = self._generate_training_data(10000)
        
        # Train Random Forest
        self.model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.model.fit(X_train, y_train)
        self.is_trained = True
        print("✅ ML Model trained successfully!")
    
    def _generate_training_data(self, n_samples: int) -> Tuple[np.ndarray, np.ndarray]:
        """Generate synthetic training dataset"""
        X = []
        y = []
        
        for _ in range(n_samples):
            # Features: [source_port, dest_port, packet_size, protocol_encoded]
            is_malicious = random.random() < 0.3
            
            if is_malicious:
                attack_type = random.choice([1, 2, 3])  # port_scan, ddos, sql_injection
                
                if attack_type == 1:  # Port scan
                    features = [
                        random.randint(1024, 65535),  # source_port
                        random.randint(1, 1024),       # dest_port (low)
                        random.randint(40, 100),       # small packet
                        0                              # TCP
                    ]
                elif attack_type == 2:  # DDoS
                    features = [
                        random.randint(1024, 65535),
                        80,                            # common target
                        random.randint(1000, 1500),    # large packet
                        0
                    ]
                else:  # SQL injection
                    features = [
                        random.randint(1024, 65535),
                        3306,                          # MySQL
                        random.randint(200, 800),
                        0
                    ]
                y.append(attack_type)
            else:
                # Normal traffic
                features = [
                    random.randint(1024, 65535),
                    random.choice([80, 443, 22, 3306]),
                    random.randint(64, 1500),
                    random.randint(0, 3)
                ]
                y.append(0)  # Normal
            
            X.append(features)
        
        return np.array(X), np.array(y)
    
    def extract_features(self, packet: Packet) -> np.ndarray:
        """Extract features from a packet for ML prediction"""
        protocol_map = {"TCP": 0, "UDP": 1, "HTTP": 2, "HTTPS": 3}
        
        features = [
            packet.source_port,
            packet.dest_port,
            packet.size,
            protocol_map.get(packet.protocol, 0)
        ]
        
        return np.array(features).reshape(1, -1)
    
    def predict_threat(self, packet: Packet) -> ThreatAlert | None:
        """Analyze packet and return threat alert if malicious"""
        if not self.is_trained:
            return None
        
        features = self.extract_features(packet)
        prediction = self.model.predict(features)[0]
        confidence = self.model.predict_proba(features)[0][prediction]
        
        # 0 = Normal, 1 = Port Scan, 2 = DDoS, 3 = SQL Injection
        threat_map = {
            0: None,
            1: TrafficType.PORT_SCAN,
            2: TrafficType.DDOS,
            3: TrafficType.SQL_INJECTION
        }
        
        threat_type = threat_map.get(prediction)
        
        if threat_type and confidence > 0.6:  # Confidence threshold
            return ThreatAlert(
                id=self._generate_id(),
                threat_type=threat_type,
                confidence=float(confidence),
                source_ip=packet.source_ip,
                target_ip=packet.dest_ip,
                timestamp=datetime.now(),
                details=f"Detected {threat_type.value} with {confidence:.2%} confidence"
            )
        
        return None
    
    def _generate_id(self) -> str:
        return ''.join(random.choices(string.ascii_letters + string.digits, k=12))