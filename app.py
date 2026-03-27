from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib
from datetime import datetime

# import database functions
from database import init_db, insert_record, get_all_records


# -------------------------
# INITIALIZE APP
# -------------------------

app = Flask(__name__)

# initialize database on startup
init_db()


# -------------------------
# LOAD ML MODELS
# -------------------------

energy_model = joblib.load("ml/energy_model.pkl")

anomaly_model = joblib.load("ml/anomaly_model.pkl")

behavior_model = joblib.load("ml/behavior_model.pkl")

scaler = joblib.load("ml/scaler.pkl")

# -------------------------
# ANOMALY EXPLANATION ENGINE
# -------------------------

def explain_anomaly(temp, humidity, motion, hour, energy):

    reasons = []

    if temp > 35:
        reasons.append("Unusually high temperature")

    elif temp < 10:
        reasons.append("Unusually low temperature")

    if humidity > 80:
        reasons.append("Humidity extremely high")

    elif humidity < 20:
        reasons.append("Humidity extremely low")

    if motion == 1 and (hour >= 0 and hour <= 5):
        reasons.append("Unexpected motion detected at night")

    if energy > 120:
        reasons.append("Energy consumption unusually high")

    if len(reasons) == 0:
        reasons.append("Unknown unusual pattern detected by AI")

    return reasons

# -------------------------
# AUTOMATION RULE ENGINE
# -------------------------

def automation(temp, humidity, motion, anomaly):

    actions = []

    if motion == 1:
        actions.append("Lights ON")

    else:
        actions.append("Lights OFF")

    if temp > 30:
        actions.append("AC ON")

    elif temp < 18:
        actions.append("Heater ON")

    if humidity > 70:
        actions.append("Dehumidifier ON")

    if anomaly == "Anomaly":
        actions.append("Send Alert to User")

    if len(actions) == 0:
        actions.append("System Normal")

    return actions


# -------------------------
# HOME PAGE
# -------------------------

@app.route("/")
def home():

    return render_template("index.html")


# -------------------------
# ML PREDICTION ROUTE
# -------------------------

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json()

        temp = float(data["temp"])

        humidity = float(data["humidity"])

        motion = int(data["motion"])

        hour = datetime.now().hour


        # prepare input
        X = np.array([[temp, humidity, motion, hour]])


        # ENERGY PREDICTION
        energy = energy_model.predict(X)[0]


        # SCALE DATA
        X_scaled = scaler.transform(X)


        # ANOMALY DETECTION
        anomaly_result = anomaly_model.predict(X_scaled)[0]

        anomaly = "Anomaly" if anomaly_result == -1 else "Normal"
        # anomaly explanation
        # anomaly explanation (ALWAYS set this)
        if anomaly == "Anomaly":
            anomaly_reason = explain_anomaly(temp, humidity, motion, hour, energy)
        else:
            anomaly_reason = ["System operating normally"]



        # BEHAVIOR CLUSTERING
        behavior = int(behavior_model.predict(X_scaled)[0])


        # AUTOMATION
        actions = automation(temp, humidity, motion, anomaly)


        # SAVE TO DATABASE
        insert_record(
            temp,
            humidity,
            motion,
            hour,
            float(energy),
            anomaly,
            behavior
        )


        # RETURN RESPONSE
        return jsonify({

    "energy": round(float(energy), 2),

    "anomaly": anomaly,

    "anomaly_reason": anomaly_reason,

    "behavior": behavior,

    "actions": actions

})



    except Exception as e:

        return jsonify({

            "error": str(e)

        })


# -------------------------
# GET DATA FOR GRAPHS
# -------------------------

@app.route("/get-data")
def get_data():

    rows = get_all_records()

    data = []

    for row in rows:

        data.append({

            "id": row[0],

            "temperature": row[1],

            "humidity": row[2],

            "motion": row[3],

            "hour": row[4],

            "energy": row[5],

            "anomaly": row[6],

            "behavior": row[7],

            "timestamp": row[8]

        })

    return jsonify(data)


# -------------------------
# RUN SERVER
# -------------------------

if __name__ == "__main__":
    # Change port to 5001 to avoid Mac "AirPlay" conflict
    app.run(debug=True, port=5001)
