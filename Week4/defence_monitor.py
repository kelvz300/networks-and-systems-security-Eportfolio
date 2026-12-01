import csv
import hashlib
import re
from datetime import datetime, timezone
from pathlib import Path

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
    r"import os",
]


def log_alert(message: str, log_file: str = "security_alerts.log") -> None:
    timestamp = datetime.now(timezone.utc).isoformat()
    entry = f"[{timestamp}] {message}"
    print(entry)
    with open(log_file, mode="a", encoding="utf-8") as f:
        f.write(entry + "\n")


def calculate_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def check_host_layer(target_dir: str = "monitored_files", csv_path: str = "baseline.csv") -> int:
    alerts = 0
    baseline = {}
    with open(csv_path, mode="r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            baseline[row["file_name"]] = row["sha256_hash"]

    folder = Path(target_dir)
    for item in sorted(folder.rglob("*")):
        if item.is_file():
            rel = str(item.relative_to(folder))
            current_hash = calculate_sha256(item)

            if rel not in baseline:
                log_alert(f"HOST-FIM ALERT: Unauthorized new file detected -> {rel}")
                alerts += 1
            elif current_hash != baseline[rel]:
                log_alert(f"HOST-FIM ALERT: File tampering detected -> {rel}")
                alerts += 1

            content = item.read_text(encoding="utf-8", errors="ignore")
            for pattern in SIGNATURES:
                if re.search(pattern, content):
                    log_alert(f"HOST-SIG ALERT: Signature '{pattern}' matched in -> {rel}")
                    alerts += 1
    return alerts


def check_network_layer(outbound_logs: list[dict], max_connections_per_min: int = 10) -> int:
    alerts = 0
    for record in outbound_logs:
        host = record["host"]
        conn_count = record["outbound_connections"]
        unique_dests = record["unique_destinations"]

        if conn_count > max_connections_per_min or unique_dests > 5:
            log_alert(
                f"NET-ANOMALY ALERT: Possible worm/scan activity from {host} "
                f"({conn_count} outbound conns, {unique_dests} unique targets) -> CONTAINMENT: Rate-limit & isolate host"
            )
            alerts += 1
    return alerts


if __name__ == "__main__":
    simulated_traffic = [
        {"host": "10.0.1.12", "outbound_connections": 3, "unique_destinations": 2},
        {"host": "10.0.1.27", "outbound_connections": 42, "unique_destinations": 38},
        {"host": "10.0.1.45", "outbound_connections": 5, "unique_destinations": 1},
    ]

    print("=== Running Layered Defence-in-Depth Monitor ===")
    host_alerts = check_host_layer()
    net_alerts = check_network_layer(simulated_traffic, max_connections_per_min=10)
    print(f"\nMonitoring cycle complete: {host_alerts + net_alerts} total alert(s) logged to 'security_alerts.log'.")