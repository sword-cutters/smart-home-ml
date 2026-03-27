let energyChart = null;
let tempChart = null;
let humidityChart = null;
let behaviorChart = null;

// ==========================================
// ⚙️ SIMULATION SETTINGS (Offline Mode)
// ==========================================
let simulationInterval = null;
let isRunning = false;

// Starting Values
let currentTemp = 24.0;
let currentHumidity = 45;
let currentMotion = 0;


// =============================
// TOGGLE SIMULATION
// =============================
function toggleSimulation() {
    const btn = document.getElementById("simBtn");
    
    if (isRunning) {
        // STOP
        clearInterval(simulationInterval);
        isRunning = false;
        btn.innerText = "Start Simulation";
        btn.style.background = "#22c55e"; // Green
    } else {
        // START
        isRunning = true;
        btn.innerText = "Stop Simulation";
        btn.style.background = "#ef4444"; // Red
        
        // Run immediately, then every 3 seconds
        runSimulationStep();
        simulationInterval = setInterval(runSimulationStep, 3000);
    }
}


// =============================
// SIMULATION LOGIC (Random Walk)
// =============================
function runSimulationStep() {
    // 1. Drift Temperature (+/- 0.5 degrees)
    currentTemp += (Math.random() - 0.5); 
    if(currentTemp < 15) currentTemp = 15; 
    if(currentTemp > 35) currentTemp = 35; 

    // 2. Drift Humidity (+/- 2%)
    currentHumidity += (Math.random() - 0.5) * 4; 
    if(currentHumidity < 30) currentHumidity = 30;
    if(currentHumidity > 90) currentHumidity = 90;

    // 3. Randomize Motion (10% chance)
    if (Math.random() > 0.9) {
        currentMotion = currentMotion === 0 ? 1 : 0;
    }

    // 4. Update Inputs
    document.getElementById("temp").value = currentTemp.toFixed(1);
    document.getElementById("humidity").value = Math.floor(currentHumidity);
    document.getElementById("motion").value = currentMotion;

    // 5. Run Prediction
    predict();
}


// =============================
// MAIN AI PREDICTION
// =============================
function predict() {
    const tempVal = document.getElementById("temp").value || 25;
    const humVal = document.getElementById("humidity").value || 50;
    const motionVal = document.getElementById("motion").value || 0;

    fetch("/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ temp: tempVal, humidity: humVal, motion: motionVal })
    })
    .then(response => response.json())
    .then(data => {
        // Update Text Cards
        document.getElementById("energy").innerHTML = data.energy + " kWh";
        
        const anomalyElem = document.getElementById("anomaly");
        anomalyElem.innerHTML = data.anomaly;
        anomalyElem.style.color = data.anomaly === "Anomaly" ? "#f87171" : "#34d399";

        document.getElementById("reason").innerHTML = (data.anomaly_reason || []).join(", ");
        document.getElementById("behavior").innerHTML = "Cluster " + data.behavior;
        document.getElementById("actions").innerHTML = data.actions.join(", ");

        // Refresh Graphs
        loadGraphs();
    })
    .catch(error => console.error("Prediction error:", error));
}


// =============================
// LOAD AND UPDATE GRAPHS (Original Style)
// =============================
function loadGraphs() {
    fetch("/get-data")
    .then(response => response.json())
    .then(data => {
        // Only show last 20 points
        const recent = data.slice(-20);
        const labels = recent.map(d => new Date(d.timestamp).toLocaleTimeString());

        // ---------------- ENERGY GRAPH ----------------
        if (energyChart) energyChart.destroy();
        energyChart = new Chart(document.getElementById("energyChart"), {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Energy Usage",
                    data: recent.map(d => d.energy),
                    borderColor: "#38bdf8",
                    backgroundColor: "rgba(56,189,248,0.2)",
                    fill: true,
                    tension: 0.4
                }]
            },
            options: { animation: false }
        });

        // ---------------- TEMP GRAPH ----------------
        if (tempChart) tempChart.destroy();
        tempChart = new Chart(document.getElementById("tempChart"), {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Temperature",
                    data: recent.map(d => d.temperature),
                    borderColor: "#f87171",
                    backgroundColor: "rgba(248,113,113,0.2)",
                    fill: true,
                    tension: 0.4
                }]
            },
            options: { animation: false }
        });

        // ---------------- HUMIDITY GRAPH ----------------
        if (humidityChart) humidityChart.destroy();
        humidityChart = new Chart(document.getElementById("humidityChart"), {
            type: "line",
            data: {
                labels: labels,
                datasets: [{
                    label: "Humidity",
                    data: recent.map(d => d.humidity),
                    borderColor: "#34d399",
                    backgroundColor: "rgba(52,211,153,0.2)",
                    fill: true,
                    tension: 0.4
                }]
            },
            options: { animation: false }
        });

        // ---------------- BEHAVIOR GRAPH ----------------
        if (behaviorChart) behaviorChart.destroy();
        behaviorChart = new Chart(document.getElementById("behaviorChart"), {
            type: "scatter",
            data: {
                datasets: [
                    { label: "Normal", data: data.filter(d => d.behavior == 0).map(d => ({x: d.temperature, y: d.humidity})), backgroundColor: "#38bdf8" },
                    { label: "Active", data: data.filter(d => d.behavior == 1).map(d => ({x: d.temperature, y: d.humidity})), backgroundColor: "#facc15" },
                    { label: "High Usage", data: data.filter(d => d.behavior == 2).map(d => ({x: d.temperature, y: d.humidity})), backgroundColor: "#f87171" }
                ]
            },
            options: {
                animation: false,
                scales: {
                    x: { title: { display: true, text: "Temperature" } },
                    y: { title: { display: true, text: "Humidity" } }
                }
            }
        });
    });
}

// Load graphs on page load
window.onload = loadGraphs;