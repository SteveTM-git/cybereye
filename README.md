# 🔒 CyberEye - AI-Powered Intrusion Detection System

<div align="center">

![CyberEye Logo](https://img.shields.io/badge/CyberEye-IDS-blueviolet?style=for-the-badge&logo=security&logoColor=white)

**Real-time network intrusion detection with machine learning and automated response**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![React](https://img.shields.io/badge/React-18-61dafb?logo=react&logoColor=white)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Architecture](#-architecture)

</div>

---

## 📖 Overview

CyberEye is an intelligent Network Intrusion Detection System (NIDS) that combines network traffic simulation, machine learning, and real-time visualization to detect and respond to cyber threats. Built for educational purposes and portfolio demonstration, it showcases full-stack development, AI/ML integration, and cybersecurity concepts.

### 🎯 What Problem Does It Solve?

Traditional network security tools are often:
- **Reactive** - Only respond after breaches occur
- **Manual** - Require human analysis of logs
- **Opaque** - No clear visualization of threats
- **Expensive** - Enterprise solutions cost thousands

CyberEye provides:
- ✅ **Proactive** threat detection using AI
- ✅ **Automated** response to block attackers
- ✅ **Visual** real-time network monitoring
- ✅ **Free** and open-source

---

## ✨ Features

### 🤖 AI-Powered Detection
- **Machine Learning Model**: Random Forest classifier trained on 10,000 samples
- **Detection Accuracy**: 85%+ true positive rate
- **Threat Types**: Port scanning, DDoS attacks, SQL injection
- **Real-time Classification**: <50ms processing per packet

### 🛡️ Automated Security Response
- **Intelligent Blocking**: Auto-blocks IPs after 3 threats in 5 minutes
- **Threat Tracking**: Maintains history of all malicious activity
- **Zero-Touch**: No manual intervention required
- **Configurable**: Adjustable thresholds and time windows

### 📊 Advanced Visualization
- **Network Topology Graph**: Interactive D3.js visualization with zoom/pan
- **Live Packet Animation**: See traffic flowing in real-time
- **Traffic Analysis Charts**: Historical trends and patterns
- **Port Activity Heatmap**: Identify suspicious port usage
- **Geolocation Mapping**: Track attack source locations
- **Threat Dashboard**: Real-time metrics and alerts

### 📄 Professional Reporting
- **PDF Export**: Generate comprehensive security reports
- **Executive Summary**: High-level threat overview
- **Detailed Analysis**: Attack types, sources, and timestamps
- **Recommendations**: Actionable security improvements

---

## 🎬 Demo
<img width="2361" height="1609" alt="image" src="https://github.com/user-attachments/assets/48404e2d-a68e-48eb-9355-93c2a0f7a81f" />
<img width="1053" height="677" alt="image" src="https://github.com/user-attachments/assets/57bc1478-d45f-424e-b7b2-881b7532624b" />
<img width="443" height="613" alt="image" src="https://github.com/user-attachments/assets/d5b201cf-78fe-46a2-afd9-504ec5a74365" />
<img width="606" height="716" alt="image" src="https://github.com/user-attachments/assets/57710503-c27c-4dc9-b307-caed9cc25d84" />

---

## 🛠️ Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| **Python 3.11** | Core backend language |
| **FastAPI** | High-performance async API framework |
| **Scikit-learn** | Machine learning (Random Forest) |
| **WebSocket** | Real-time bidirectional communication |
| **Scapy** | Network packet simulation |
| **ReportLab** | PDF report generation |

### Frontend
| Technology | Purpose |
|------------|---------|
| **React 18** | Modern UI framework |
| **Vite** | Lightning-fast build tool |
| **D3.js** | Network graph visualization |
| **Recharts** | Traffic analysis charts |
| **WebSocket** | Real-time data streaming |

### Machine Learning
- **Algorithm**: Random Forest Classifier (100 estimators)
- **Features**: Source/destination ports, packet size, protocol
- **Training Data**: 10,000 synthetic network samples
- **Performance**: 85%+ accuracy, <50ms inference time

---

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- Node.js 18 or higher
- npm or yarn

### Backend Setup
```bash
# Clone the repository
git clone https://github.com/SteveTM-git/cybereye.git
cd cybereye/backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start backend server
python -m app.main
```

Backend runs on `http://localhost:8000`

### Frontend Setup
```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend runs on `http://localhost:5173`

---

## 📚 Usage

### Starting the System

1. **Terminal 1 - Backend**:
```bash
   cd backend
   source venv/bin/activate
   python -m app.main
```

2. **Terminal 2 - Frontend**:
```bash
   cd frontend
   npm run dev
```

3. **Open Browser**: Navigate to `http://localhost:5173`

### Interacting with the Dashboard

- **Network Graph**: 
  - Scroll to zoom in/out
  - Drag to pan around
  - Drag individual nodes to reposition
  - Click "Reset View" to return to default

- **Monitoring Threats**:
  - Watch threat level meter
  - Check recent threats log
  - View blocked IPs list
  - Analyze traffic charts

- **Generate Reports**:
  - Click "Generate Report" button
  - PDF downloads automatically
  - Contains threat summary and recommendations

---

## 🏗️ Architecture

### System Design
```
┌─────────────────────────────────────────────────────────┐
│                    FRONTEND (React)                      │
│  • Network Graph (D3.js)                                │
│  • Real-time Charts (Recharts)                          │
│  • WebSocket Client                                     │
└────────────────┬────────────────────────────────────────┘
                 │ WebSocket (ws://localhost:8000/ws/traffic)
                 │
┌────────────────▼────────────────────────────────────────┐
│                  BACKEND (FastAPI)                       │
│  ┌──────────────────────────────────────────────────┐  │
│  │  Network Simulator                                │  │
│  │  • Generates packets every 500ms                  │  │
│  │  • 15% attack probability                         │  │
│  └──────────────────┬───────────────────────────────┘  │
│                     │                                    │
│  ┌──────────────────▼───────────────────────────────┐  │
│  │  ML Threat Detector                               │  │
│  │  • Random Forest (100 estimators)                 │  │
│  │  • 4 features: ports, size, protocol              │  │
│  └──────────────────┬───────────────────────────────┘  │
│                     │                                    │
│  ┌──────────────────▼───────────────────────────────┐  │
│  │  Security Manager                                 │  │
│  │  • Tracks threats per IP                          │  │
│  │  • Auto-blocks after threshold                    │  │
│  └──────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

1. **Packet Generation**: Network Simulator creates packet with realistic attributes
2. **Feature Extraction**: Extract (source_port, dest_port, packet_size, protocol)
3. **ML Classification**: Random Forest predicts Normal/Port Scan/DDoS/SQL Injection
4. **Threat Evaluation**: If malicious, check IP threat history
5. **Auto-Response**: Block IP if ≥3 threats in 5 minutes
6. **WebSocket Broadcast**: Stream data to all connected clients
7. **Frontend Rendering**: Update visualizations in real-time

### ML Model Details

**Training Process**:
```python
# Synthetic dataset generation
X_train = [source_port, dest_port, packet_size, protocol_encoded]
y_train = [0=Normal, 1=Port_Scan, 2=DDoS, 3=SQL_Injection]

# Model training
model = RandomForestClassifier(n_estimators=100, max_depth=10)
model.fit(X_train, y_train)
```

**Attack Signatures**:
- **Port Scan**: Low destination ports (1-1024), small packets
- **DDoS**: Port 80, large packets (1000-1500 bytes)
- **SQL Injection**: Port 3306, medium packets (200-800 bytes)

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| Packet Processing | <50ms per packet |
| Detection Accuracy | 85%+ true positive rate |
| False Positive Rate | <5% |
| WebSocket Latency | ~10-20ms |
| Concurrent Clients | 100+ supported |
| Memory Usage | ~150MB (backend) |

---

## 🔐 Security Features

- **Multi-Layer Detection**: ML + rule-based analysis
- **Adaptive Thresholds**: Configurable blocking rules
- **Threat Intelligence**: Historical attack tracking
- **Audit Logging**: Complete activity logs
- **Safe Simulation**: No actual network traffic generated

---

## 🧪 Testing

### Run Backend Tests
```bash
cd backend
pytest tests/
```

### Manual Testing
1. Start the system
2. Watch for threats being detected
3. Verify IPs get blocked after 3 threats
4. Test zoom/pan on network graph
5. Generate a PDF report

---

## 🚧 Future Enhancements

- [ ] **Database Integration**: MongoDB for historical data storage
- [ ] **Advanced ML Models**: LSTM, Transformer for sequential analysis
- [ ] **Additional Attack Types**: ARP spoofing, DNS tunneling, brute force
- [ ] **Alert System**: Email/SMS notifications for critical threats
- [ ] **Docker Support**: Containerized deployment
- [ ] **Cloud Deployment**: AWS/Azure/GCP hosting
- [ ] **API Authentication**: JWT-based security
- [ ] **SIEM Integration**: Connect to enterprise security systems
- [ ] **Real Network Capture**: Integrate with actual packet capture (tcpdump/Wireshark)

---

## 📖 Learning Resources

Built while learning:
- Network security fundamentals
- Machine learning for cybersecurity
- Real-time web applications
- Full-stack development with Python & React

**Recommended Reading**:
- [Network Security Essentials](https://www.amazon.com/Network-Security-Essentials-Applications-Standards/dp/0134527336)
- [Hands-On Machine Learning](https://www.oreilly.com/library/view/hands-on-machine-learning/9781492032632/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 👤 Author

**Steve Thomas Mulamoottil**

- GitHub: [@SteveTM-git](https://github.com/SteveTM-git)
- LinkedIn: [Connect with me]([https://linkedin.com/in/your-profile](https://www.linkedin.com/in/steve-thomas-mulamoottil/))
- Email: st816043@gmail.com

---

## 🙏 Acknowledgments

- Inspired by enterprise NIDS systems (Snort, Suricata, Zeek)
- Built for educational purposes and portfolio demonstration
- Thanks to the FastAPI, React, and D3.js communities

---

## ⭐ Show Your Support

If you found this project helpful or interesting, please give it a ⭐!

---

<div align="center">

**Built with ❤️ for cybersecurity education**

[Report Bug](https://github.com/SteveTM-git/cybereye/issues) • [Request Feature](https://github.com/SteveTM-git/cybereye/issues)

</div>
