# 🔐 OCPP Spoofing Detection using Machine Learning

## 📌 Overview

This project focuses on detecting spoofing and cyber attacks in EV charging networks using Machine Learning. It simulates real-world attack scenarios like Man-in-the-Middle (MITM) and analyzes communication patterns in OCPP (Open Charge Point Protocol) to identify malicious behavior.

---

## 🚀 Features

✔ MITM Attack Simulation
✔ ML-based Spoofing Detection
✔ Attack Classification (Normal vs Malicious Traffic)
✔ Real-time Monitoring Dashboard
✔ EV Charging Network Visualization
✔ AI-based Attack Prediction

---

## 🧠 Technologies Used

* Python
* Machine Learning (Scikit-learn / TensorFlow)
* Flask / Streamlit (Dashboard)
* Pandas, NumPy (Data Processing)
* Network Simulation

---

## ⚡ How It Works

1. Simulate EV charging communication using OCPP protocol
2. Inject MITM and spoofing attacks into the network
3. Capture and log network traffic data
4. Preprocess data for training
5. Train ML model to detect spoofing attacks
6. Classify traffic into normal or attack categories
7. Display results in a real-time dashboard

---

## 📊 Output

* Attack Detection Alerts
* Classification Results
* Network Visualization
* Real-time Logs

---

## ▶️ Running the Project

Follow these steps to run the complete OCPP Spoofing Detection system:

### 1️⃣ Start Central Server

```bash
python src/server.py
```

### 2️⃣ Start MITM Proxy (Attack Simulation)

```bash
python src/mitm_proxy.py
```

### 3️⃣ Start Charging Station Simulator

```bash
python src/charging_station_simulator.py
```

### 4️⃣ Launch Dashboard

```bash
streamlit run app/app.py
```

---

## ⚠️ Execution Flow

* Start components **in the same order**
* Keep each running in **separate terminals**
* The dashboard will display:

  * Real-time logs
  * Attack detection alerts
  * Classification results

---

## 🖥️ System Workflow

1. Server handles OCPP communication
2. MITM proxy intercepts and injects spoofing attacks
3. Charging simulator generates EV charging data
4. ML model detects and classifies attacks
5. Dashboard visualizes results in real time


---

## 📂 Project Structure

```
ocpp-spoofing-detection-ml/
│── app.py
│── model/
│── dataset/
│── attack_simulation/
│── dashboard/
│── logs/
│── requirements.txt
│── README.md
```

---

## 📌 Future Improvements

* Deep Learning-based detection models
* Cloud deployment (AWS / Azure)
* Integration with real EV charging stations
* Advanced anomaly detection techniques

---

## 👩‍💻 Author

Ananya B
