import re
from pathlib import Path

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
    r"import os",
]


def scan_file(file_path: Path, patterns: list[str]) -> list[tuple[int, str, str]]:
    matches = []
    content = file_path.read_text(encoding="utf-8", errors="ignore")
    for line_num, line in enumerate(content.splitlines(), start=1):
        for pattern in patterns:
            if re.search(pattern, line):
                matches.append((line_num, pattern, line.strip()))
    return matches


def scan_directory(target_dir: str = "monitored_files") -> None:
    folder = Path(target_dir)
    flagged_files = 0

    for item in sorted(folder.rglob("*")):
        if item.is_file():
            relative_name = str(item.relative_to(folder))
            findings = scan_file(item, SIGNATURES)
            if findings:
                flagged_files += 1
                print(f"[INFECTED] {relative_name} matched {len(findings)} signature(s):")
                for line_num, pattern, snippet in findings:
                    print(f"           Line {line_num} | Pattern: '{pattern}' | Code: {snippet}")
            else:
                print(f"[CLEAN]    {relative_name}")

    print(f"\nScan complete: {flagged_files} suspicious file(s) flagged.")


if __name__ == "__main__":
    scan_directory()