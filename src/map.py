import folium

# -----------------------------
# Receiver locations (lat, lon)
# -----------------------------
receivers = {
    "R1": (28.6140, 77.2080),
    "R2": (28.6140, 77.2120),
    "R3": (28.6170, 77.2100)
}

# -----------------------------
# Targets with risk levels
# -----------------------------
targets = [
    {
        "name": "T1 - HIGH RISK",
        "location": (28.6155, 77.2100),
        "color": "red",
        "priority": "SAVE FIRST"
    },
    {
        "name": "T2 - MEDIUM RISK",
        "location": (28.6165, 77.2130),
        "color": "orange",
        "priority": "SAVE NEXT"
    },
    {
        "name": "T3 - LOW RISK",
        "location": (28.6180, 77.2090),
        "color": "green",
        "priority": "SAVE LATER"
    }
]

# -----------------------------
# Create map
# -----------------------------
m = folium.Map(location=(28.6155, 77.2100), zoom_start=16)

# -----------------------------
# Add receivers to map
# -----------------------------
for name, loc in receivers.items():
    folium.Marker(
        loc,
        popup=f"Receiver {name}",
        icon=folium.Icon(color="blue", icon="signal")
    ).add_to(m)

# -----------------------------
# Add targets to map
# -----------------------------
for t in targets:
    folium.Marker(
        t["location"],
        popup=f"{t['name']}<br>{t['priority']}",
        icon=folium.Icon(color=t["color"], icon="info-sign")
    ).add_to(m)

# -----------------------------
# Save map
# -----------------------------
m.save("rescue_priority_map.html")

print("Rescue Priority Map created. Open rescue_priority_map.html")
