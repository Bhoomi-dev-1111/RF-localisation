import matplotlib.pyplot as plt
import numpy as np

# -----------------------------
# RECEIVER POSITIONS (fixed)
# -----------------------------
receivers = {
    "R1": (0, 0),
    "R2": (10, 0),
    "R3": (5, 8)
}

# -----------------------------
# TARGETS WITH RSSI VALUES
# (Higher RSSI = closer = more danger)
# -----------------------------
targets = {
    "T1": {"pos": (4, 3), "rssi": -40},  # High risk
    "T2": {"pos": (8, 6), "rssi": -55},  # Medium risk
    "T3": {"pos": (1, 7), "rssi": -70}   # Low risk
}

# -----------------------------
# RSSI → RISK CLASSIFICATION
# -----------------------------
def classify_risk(rssi):
    if rssi > -50:
        return "HIGH RISK"
    elif rssi > -65:
        return "MEDIUM RISK"
    else:
        return "LOW RISK"

# -----------------------------
# PLOTTING
# -----------------------------
plt.figure(figsize=(8, 6))

# Plot receivers
for name, (x, y) in receivers.items():
    plt.scatter(x, y, color='blue', s=100)
    plt.text(x+0.1, y+0.1, name)

# Plot targets
for name, data in targets.items():
    x, y = data["pos"]
    rssi = data["rssi"]
    risk = classify_risk(rssi)

    if risk == "HIGH RISK":
        color = 'red'
    elif risk == "MEDIUM RISK":
        color = 'orange'
    else:
        color = 'green'

    plt.scatter(x, y, color=color, s=120, marker='x')
    plt.text(x+0.1, y+0.1, f"{name}\n{risk}")

# Graph settings
plt.title("RF-Based Disaster Rescue Priority Map")
plt.xlabel("X Position (meters)")
plt.ylabel("Y Position (meters)")
plt.grid(True)

plt.show()
