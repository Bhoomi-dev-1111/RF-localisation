import folium
import random
import json

# Base location
BASE_LAT = 30.3549
BASE_LON = 76.3637

# --------------------
# READ RSSI DATA
# --------------------
rssi_values = []
with open("Backend/rssi_log.txt", "r") as f:
    for line in f:
        try:
            rssi_values.append(int(line.split(",")[-1]))
        except:
            pass

rssi_values.sort(reverse=True)
n = len(rssi_values)

high = rssi_values[:n//3]
medium = rssi_values[n//3:2*n//3]
low = rssi_values[2*n//3:]

# --------------------
# CREATE MAP
# --------------------
m = folium.Map(location=[BASE_LAT, BASE_LON], zoom_start=18)

def plot(vals, color, label):
    for r in vals:
        folium.CircleMarker(
            location=[
                BASE_LAT + random.uniform(-0.0003, 0.0003),
                BASE_LON + random.uniform(-0.0003, 0.0003)
            ],
            radius=7,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=f"{label} | RSSI {r}"
        ).add_to(m)

plot(high, "red", "HIGH")
plot(medium, "orange", "MEDIUM")
plot(low, "green", "LOW")

# --------------------
# PURPLE BLINKING RESCUE MARKERS
# --------------------
with open("Backend/rescued_locations.json", "r") as f:
    rescued = json.load(f)

for loc in rescued:
    folium.Marker(
        location=[loc["lat"], loc["lon"]],
        icon=folium.DivIcon(
            html="""
            <div class="pulse"></div>
            """
        ),
        popup="✅ Rescue in progress"
    ).add_to(m)

# --------------------
# BLINKING CSS (PURPLE)
# --------------------
m.get_root().html.add_child(folium.Element("""
<style>
.pulse {
  width: 18px;
  height: 18px;
  background: purple;
  border-radius: 50%;
  animation: pulse 1.4s infinite;
}
@keyframes pulse {
  0% { transform: scale(0.8); opacity: 1; }
  70% { transform: scale(1.8); opacity: 0; }
  100% { opacity: 0; }
}
</style>
"""))

# --------------------
# SAVE MAP
# --------------------
m.save("Frontend/priority_map.html")
print("✅ Map updated with PURPLE blinking rescue markers")
