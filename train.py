import numpy as np
import pandas as pd
import os
import joblib

from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Create ml folder if it doesn't exist
os.makedirs("ml", exist_ok=True)

print("🔄 Generating Synthetic Data...")

# --------------------------
# CREATE SYNTHETIC DATASET (Math Formulas)
# --------------------------
np.random.seed(42)
n = 500

# Random inputs
temperature = np.random.uniform(18, 40, n)
humidity = np.random.uniform(30, 90, n)
motion = np.random.randint(0, 2, n)
hour = np.random.randint(0, 24, n)

# Logic: Energy = Temp * 1.5 + Humidity * 0.8 + Motion * 10
energy = (
    temperature * 1.5 +
    humidity * 0.8 +
    motion * 10 +
    hour * 0.5 +
    np.random.normal(0, 2, n) # Add random noise
)

data = pd.DataFrame({
    "temperature": temperature,
    "humidity": humidity,
    "motion": motion,
    "hour": hour,
    "energy": energy
})

# --------------------------
# TRAIN MODELS
# --------------------------
X = data[["temperature", "humidity", "motion", "hour"]]
y = data["energy"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
joblib.dump(scaler, "ml/scaler.pkl")

print("Training Energy Model...")
energy_model = RandomForestRegressor(n_estimators=100)
energy_model.fit(X, y)
joblib.dump(energy_model, "ml/energy_model.pkl")

print("Training Anomaly Model...")
anomaly_model = IsolationForest(contamination=0.05)
anomaly_model.fit(X_scaled)
joblib.dump(anomaly_model, "ml/anomaly_model.pkl")

print("Training Behavior Model...")
behavior_model = KMeans(n_clusters=3)
behavior_model.fit(X_scaled)
joblib.dump(behavior_model, "ml/behavior_model.pkl")

print("✅ System Reset Complete. Synthetic models saved.")