import folium
import json
import random

# --------------------
# BASE LOCATION
# --------------------
BASE_LAT = 30.3549
BASE_LON = 76.3637

# --------------------
# READ RSSI VALUES
# --------------------
rssi_values = []
with open("Backend/rssi_log.txt", "r") as f:
    for line in f:
        try:
            rssi = int(line.strip().split(",")[-1])
            rssi_values.append(rssi)
        except:
            pass

if len(rssi_values) == 0:
    print("❌ No RSSI data found")
    exit()

# --------------------
# CLASSIFY RISK
# --------------------
rssi_values.sort(reverse=True)
n = len(rssi_values)

high = rssi_values[: n//3]
medium = rssi_values[n//3 : 2*n//3]
low = rssi_values[2*n//3 :]

# --------------------
# CREATE MAP
# --------------------
m = folium.Map(location=[BASE_LAT, BASE_LON], zoom_start=18)

def plot(values, color, label):
    for rssi in values:
        lat = BASE_LAT + random.uniform(-0.0003, 0.0003)
        lon = BASE_LON + random.uniform(-0.0003, 0.0003)
        folium.CircleMarker(
            location=[lat, lon],
            radius=8,
            color=color,
            fill=True,
            fill_opacity=0.7,
            popup=f"{label} Risk | RSSI {rssi}"
        ).add_to(m)

plot(high, "red", "HIGH")
plot(medium, "orange", "MEDIUM")
plot(low, "green", "LOW")

# --------------------
# PURPLE RESCUE MARKERS
# --------------------
with open("Backend/rescued_locations.json", "r") as f:
    rescued = json.load(f)

for i, loc in enumerate(rescued):
    folium.CircleMarker(
        location=[loc["lat"], loc["lon"]],
        radius=5,  # 👈 smaller size
        color="purple",
        fill=True,
        fill_color="purple",
        fill_opacity=1,
        popup="🟣 Rescue in progress",
        class_name=f"rescue-dot-{i}"
    ).add_to(m)


# --------------------
# SAVE MAP
# --------------------

# add blinking CSS
m.get_root().html.add_child(folium.Element("""
<style>
@keyframes blink {
  0%   { opacity: 1; }
  50%  { opacity: 0.2; }
  100% { opacity: 1; }
}
[class^="rescue-dot-"] {
  animation: blink 1s infinite;
}
</style>
"""))

# save map

m.save("Frontend/priority_map.html")
print("✅ Map updated successfully")
