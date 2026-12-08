import psutil
from datetime import datetime

# Configurable thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 85
PROCESS_THRESHOLD = 300


def check_health():
    alerts = []

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    processes = sum(
        1 for p in psutil.process_iter(["status"])
        if p.info["status"] == psutil.STATUS_RUNNING
    )

    print("=" * 50)
    print("       SYSTEM HEALTH MONITORING REPORT")
    print("=" * 50)

    print("Timestamp:", datetime.now().isoformat())
    print(f"CPU Usage         : {cpu}%")
    print(f"Memory Usage      : {memory}%")
    print(f"Disk Usage        : {disk}%")
    print(f"Running Processes : {processes}")

    if cpu > CPU_THRESHOLD:
        alerts.append(f"High CPU usage: {cpu}%")

    if memory > MEMORY_THRESHOLD:
        alerts.append(f"High memory usage: {memory}%")

    if disk > DISK_THRESHOLD:
        alerts.append(f"High disk usage: {disk}%")

    if processes > PROCESS_THRESHOLD:
        alerts.append(f"High process count: {processes}")

    print("-" * 50)

    if alerts:
        print("SYSTEM STATUS: WARNING")

        for alert in alerts:
            print(f"[ALERT] {alert}")
    else:
        print("SYSTEM STATUS: HEALTHY")
        print("All metrics are within configured limits.")

    print("=" * 50)


if __name__ == "__main__":
    check_health()
