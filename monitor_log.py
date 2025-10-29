import psutil
import csv
import time
from datetime import datetime

LOG_FILE = "system_monitor_log.csv"

def log_data():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cpu = psutil.cpu_percent(interval=1)
    ports = [
        (conn.laddr.port, conn.pid, psutil.Process(conn.pid).name())
        for conn in psutil.net_connections(kind='inet')
        if conn.laddr.ip == '127.0.0.1' and conn.status == 'LISTEN' and conn.pid
    ]

    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        for port, pid, name in ports:
            writer.writerow([timestamp, cpu, port, pid, name])

if __name__ == "__main__":
    print("🟢 Logging started. Press Ctrl+C to stop.")
    with open(LOG_FILE, "w", newline="") as f:
        csv.writer(f).writerow(["Timestamp", "CPU%", "Port", "PID", "Process"])
    try:
        while True:
            log_data()
            time.sleep(5)  # Log every 5 seconds
    except KeyboardInterrupt:
        print("🛑 Logging stopped.")