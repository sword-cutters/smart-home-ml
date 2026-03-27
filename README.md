# 🧠⚡ Smart AI IoT Home Automation System

A full-stack **AI-powered Smart Home Prototype** that combines **Machine Learning, IoT simulation, and real-time visualization** to intelligently manage energy usage, detect anomalies, and automate home environments.

---

## 🚀 Overview

This project simulates a **next-generation smart home system** capable of:

* 🔋 Predicting energy consumption using machine learning
* 🚨 Detecting abnormal or unsafe environmental conditions
* 🧍 Understanding user behavior patterns
* ⚙️ Automating appliances based on intelligent decisions
* 📊 Visualizing real-time data through an interactive dashboard

It demonstrates a **complete end-to-end AI pipeline** — from data generation and model training to deployment, storage, and visualization.

---

## 🧩 System Architecture

```
Frontend (Dashboard)  →  Flask Backend API  →  ML Models
         ↑                        ↓
   Real-time Charts       SQLite Database
```

---

## 🧠 Core Components

### 1. Machine Learning Engine (`train.py`)

The intelligence layer powering the system:

#### 🔌 Energy Prediction Model

* **Algorithm:** Random Forest Regressor
* **Purpose:** Predict energy usage based on:

  * Temperature 🌡️
  * Humidity 💧
  * Motion 🚶
  * Time of Day ⏰

---

#### 🚨 Anomaly Detection Model

* **Algorithm:** Isolation Forest
* **Purpose:** Identify unusual conditions such as:

  * Extreme temperature spikes
  * Sensor malfunctions
  * Unsafe environmental patterns

---

#### 🧍 Behavior Clustering Model

* **Algorithm:** K-Means Clustering
* **Purpose:** Classify user behavior into patterns:

  * 💤 Sleeping
  * 🏃 Active
  * 🚪 Away

---

### 2. Backend API (`app.py`)

A Flask server acting as the system’s control hub.

#### 🔮 `/predict` Endpoint

Handles:

* Input processing (Temp, Humidity, Motion)
* Energy prediction
* Anomaly detection
* Behavior classification

#### ⚙️ Intelligent Automation Engine

Combines:

* ML outputs
* Rule-based logic

**Example Decisions:**

* Turn on AC if temperature is high
* Activate dehumidifier if humidity spikes
* Trigger alerts for anomalies

#### 💾 Data Persistence

* Stores all predictions in **SQLite (`smart_home.db`)**
* Enables historical tracking and analytics

---

### 3. Frontend Dashboard

Built using:

* HTML, CSS, JavaScript
* Chart.js for data visualization

#### 🎛️ Features

* Manual sensor input simulation
* Real-time system feedback
* Dynamic charts:

| Chart Type      | Purpose                      |
| --------------- | ---------------------------- |
| 📈 Line Charts  | Track Temp, Humidity, Energy |
| 🔵 Scatter Plot | Visualize behavior clusters  |

---

## 🔄 Workflow

1. **User Input**

   ```
   Temperature: 35°C  
   Humidity: 85%  
   Motion: Detected  
   ```

2. **AI Processing**

   * Predicts high energy consumption
   * Flags anomaly (extreme humidity/temperature)
   * Classifies behavior

3. **Automation Response**

   ```
   ✅ AC ON  
   ✅ Dehumidifier ON  
   ✅ Lights ON  
   ⚠️ Anomaly Detected: High Temperature & Humidity  
   ```

4. **Visualization**

   * Dashboard updates instantly
   * Data logged into database

---

## ✨ Key Highlights

### 🔥 Hybrid Intelligence

Combines:

* Machine Learning → Pattern recognition
* Rule-Based Logic → Reliability & safety

---

### 🔁 Full Data Lifecycle

```
Data → Training → Prediction → Storage → Visualization
```

---

### 🧾 Explainable AI

* Human-readable anomaly explanations
* Not just *what* happened, but *why*

---

### 📊 Real-Time Insights

* Live updating charts
* Behavioral clustering visualization

---

## ⚠️ Limitations (Prototype Scope)

### 🧪 Synthetic Data

* Models trained on generated data
* Not yet reflective of real-world complexity

---

### 📡 No Physical Sensors

* Inputs are manually simulated
* Can be extended with:

  * Raspberry Pi
  * DHT11/DHT22 sensors

---

### 🔌 No Hardware Control

* Outputs are **recommendations**, not actual commands
* Future integration:

  * MQTT
  * Smart switches / IoT devices

---

### 🔄 Static Models

* Models are trained once
* No continuous learning

---

## 🚀 Future Enhancements

* 📡 Integrate real IoT sensors (Raspberry Pi / Arduino)
* 🔄 Implement online learning / auto-retraining
* ☁️ Deploy on cloud (AWS / GCP / Azure)
* 🔐 Add authentication & user profiles
* 📱 Build a mobile app interface
* 🔌 Connect to real smart home devices

---

## 🛠️ Tech Stack

| Layer         | Technology            |
| ------------- | --------------------- |
| ML            | Scikit-learn          |
| Backend       | Flask (Python)        |
| Database      | SQLite                |
| Frontend      | HTML, CSS, JavaScript |
| Visualization | Chart.js              |

---

## 🧪 How to Run

```bash
# 1. Train models
python train.py

# 2. Start backend
python app.py

# 3. Open frontend
Open index.html in browser
```

---

## 📌 Use Cases

* Smart home automation research
* AI + IoT learning projects
* Edge AI prototyping
* Energy optimization studies

---

## 🤝 Contribution

Contributions are welcome!
Feel free to fork, improve, and submit a pull request.

---

## 📜 License

MIT License

---

## 💡 Final Thought

This project is not just a demo — it’s a **blueprint for intelligent environments**, showcasing how AI and IoT can converge to build smarter, safer, and more efficient living spaces.

---
