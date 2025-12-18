import csv
import random
import datetime

# ---------- CONFIG ----------
CSV_FILE = "wifi_synthetic_dataset.csv"
NUM_ROWS = 500  # number of rows to generate
SCENARIOS = ["normal", "weak_signal", "interference", "congested"]
# -----------------------------

def generate_row(scenario):
    # Signal strength (RSSI in dBm)
    if scenario == "normal":
        rssi = random.randint(-50, -40)
        tcp_down = random.uniform(80, 120)
        tcp_up = random.uniform(70, 110)
        latency = random.uniform(3, 10)
        jitter = random.uniform(0.1, 1.0)
        loss = random.uniform(0.0, 0.5)
    elif scenario == "weak_signal":
        rssi = random.randint(-75, -60)
        tcp_down = random.uniform(30, 60)
        tcp_up = random.uniform(20, 50)
        latency = random.uniform(15, 40)
        jitter = random.uniform(1, 5)
        loss = random.uniform(1, 5)
    elif scenario == "interference":
        rssi = random.randint(-65, -50)
        tcp_down = random.uniform(40, 80)
        tcp_up = random.uniform(30, 70)
        latency = random.uniform(10, 25)
        jitter = random.uniform(0.5, 5)
        loss = random.uniform(0.5, 3)
    elif scenario == "congested":
        rssi = random.randint(-70, -55)
        tcp_down = random.uniform(20, 50)
        tcp_up = random.uniform(15, 40)
        latency = random.uniform(20, 50)
        jitter = random.uniform(2, 8)
        loss = random.uniform(2, 8)

    band = random.choice(["2.4 GHz", "5 GHz"])
    channel = random.randint(1, 48)
    ssid = random.choice(["HomeWiFi", "OfficeNet", "Anits BH"])
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return [
        timestamp,
        ssid,
        band,
        channel,
        rssi,
        round(latency, 2),
        round(tcp_down, 2),
        round(tcp_up, 2),
        round(jitter, 2),
        round(loss, 2),
        scenario
    ]

# Write CSV
with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "timestamp",
        "ssid",
        "band",
        "channel",
        "rssi_dbm",
        "latency_ms",
        "tcp_down_mbps",
        "tcp_up_mbps",
        "udp_jitter_ms",
        "udp_loss_pct",
        "scenario"
    ])
    for _ in range(NUM_ROWS):
        scenario = random.choice(SCENARIOS)
        writer.writerow(generate_row(scenario))

print(f"✅ Synthetic dataset generated: {CSV_FILE} ({NUM_ROWS} rows)")
