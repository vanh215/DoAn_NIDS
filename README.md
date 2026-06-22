# DoAn_NIDS
This repository contains the implementation of a Network Intrusion Detection System (NIDS) utilizing a Stacking Ensemble learning architecture. The system is designed to provide real-time traffic monitoring, threat classification, and automated alert delivery.

## System Overview
- **Core Architecture:** Stacking Ensemble (5 Base Models + 1 Meta-Learner).
- **Functionality:** Real-time traffic analysis, anomaly detection, and automated Telegram notifications upon detecting malicious activity.

## Getting Started
1. **Prerequisites:**
   Ensure you have all dependencies installed:
```bash
   pip install -r requirements.txt

2. **Run the Monitor Daemon:**
   Launch the system to start monitoring network traffic:
   python core_watchdog_v2.py

3. **Simulate an Attack:**
   In a separate terminal, run the following to simulate a DDoS attack:
   python test_bom.py

Project Structure
core_watchdog_v2.py: The primary monitoring daemon for real-time intrusion detection.
stacking_weights/: Directory containing the pre-trained model weights (Ensemble models, Scaler, and Label Encoder).
test_bom.py: Script for simulating attack scenarios to demonstrate system response.
