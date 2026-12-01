# Week 07: Penetration Testing — Reconnaissance, Port Scanning & Service Enumeration

## 1. Lab Overview & Ethical Scope
In this seminar, I implemented the initial reconnaissance and scanning phases of a structured penetration test using Python. All active scanning activities were strictly confined to `127.0.0.1` (`localhost`) in accordance with legal and ethical authorization boundaries.

### Repository Files
* **`whois_lookup.py`:** Performs passive DNS resolution (`socket.gethostbyname`) and queries public IP/WHOIS geolocation metadata (`Mojohost`, Detroit, US) with resilient API fallback handling.
* **`black_box_recon.py`:** Simulates external black-box HTTP header fingerprinting via `HEAD` requests to inspect exposed web server banners (`Server`, `Content-Type`, `X-Powered-By`).
* **`port_scanner.py`:** Implements a pure-Python TCP connect scanner (`socket.connect_ex`) targeting common ports on `127.0.0.1`.
* **`nmap_scanner.py`:** Wraps Nmap 7.95 via `python-nmap` (`-sV`) to perform port scanning and service/version banner enumeration across `1-1024` on `127.0.0.1`.

---

## 2. How to Run
```bash
# Install Python dependencies (requires Nmap 7.95+ installed on the host OS)
pip install requests python-nmap

# Phase 1: Passive & Black-Box Reconnaissance
python whois_lookup.py
python black_box_recon.py

# Phase 2: Localhost Active Port Scanning & Service Enumeration
python port_scanner.py
python nmap_scanner.py
