import csv
import hashlib
from datetime import datetime, timezone
from pathlib import Path


def calculate_sha256(file_path: Path) -> str:
    sha256 = hashlib.sha256()
    with file_path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def create_baseline(target_dir: str = "monitored_files", output_csv: str = "baseline.csv") -> None:
    folder = Path(target_dir)
    if not folder.exists() or not folder.is_dir():
        raise FileNotFoundError(f"Directory '{target_dir}' does not exist. Create it and add sample files first.")

    rows = []
    timestamp = datetime.now(timezone.utc).isoformat()

    for item in sorted(folder.rglob("*")):
        if item.is_file():
            relative_name = str(item.relative_to(folder))
            file_hash = calculate_sha256(item)
            rows.append([relative_name, file_hash, timestamp])
            print(f"[+] Hashed: {relative_name} -> {file_hash}")

    with open(output_csv, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["file_name", "sha256_hash", "timestamp_utc"])
        writer.writerows(rows)

    print(f"\n[✓] Baseline saved to '{output_csv}' ({len(rows)} files recorded).")


if __name__ == "__main__":
    create_baseline()