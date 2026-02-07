import subprocess, re, time
from datetime import datetime

READINGS = 33

for _ in range(READINGS):
    output = subprocess.check_output(
        ["netsh", "wlan", "show", "interfaces"],
        encoding="utf-8",
        errors="ignore"
    )

    match = re.search(r"Rssi\s*:\s*(-?\d+)", output)
    if match:
        rssi = int(match.group(1))
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open("Backend/rssi_log.txt", "a") as f:
            f.write(f"{timestamp},{rssi}\n")

        print("RSSI:", rssi)

    time.sleep(3)

print("✅ 33 readings collected")
