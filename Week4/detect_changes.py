import csv
import hashlib
from pathlib import Path


def calculate_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def load_baseline(csv_path: str = "baseline.csv") -> dict[str, str]:
    baseline = {}
    with open(csv_path, mode="r", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            baseline[row["file_name"]] = row["sha256_hash"]
    return baseline


def detect_changes(target_dir: str = "monitored_files", csv_path: str = "baseline.csv") -> None:
    baseline = load_baseline(csv_path)
    folder = Path(target_dir)

    current_files = {}
    for item in sorted(folder.rglob("*")):
        if item.is_file():
            relative_name = str(item.relative_to(folder))
            current_files[relative_name] = calculate_sha256(item)

    alerts = 0

    for file_name, expected_hash in baseline.items():
        if file_name not in current_files:
            print(f"[ALERT - DELETED]  {file_name} is missing from {target_dir}!")
            alerts += 1
        elif current_files[file_name] != expected_hash:
            print(f"[ALERT - MODIFIED] {file_name} hash mismatch! Potential tampering detected.")
            alerts += 1
        else:
            print(f"[OK]               {file_name} matches baseline.")

    for file_name in current_files:
        if file_name not in baseline:
            print(f"[ALERT - NEW FILE] {file_name} is not in the baseline!")
            alerts += 1

    if alerts == 0:
        print("\n[✓] Integrity check passed: 0 unauthorized changes detected.")
    else:
        print(f"\n[!] Integrity check failed: {alerts} suspicious change(s) detected.")


if __name__ == "__main__":
    detect_changes()