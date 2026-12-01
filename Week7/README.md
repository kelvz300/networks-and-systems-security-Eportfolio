# Week 07: Penetration Testing - Reconnaissance & Scanning

## Overview
This lab covered basic reconnaissance and scanning techniques using Python, including DNS lookups, web server fingerprinting, and localhost port scanning.

## Files
- **`whois_lookup.py`**: Resolves domains and retrieves IP/geolocation information.
- **`black_box_recon.py`**: Uses HTTP HEAD requests to inspect server headers.
- **`port_scanner.py`**: Simple TCP port scanner for `127.0.0.1`.
- **`nmap_scanner.py`**: Runs Nmap service/version detection on localhost.

## How to Run
```bash
pip install requests python-nmap

python whois_lookup.py
python black_box_recon.py
python port_scanner.py
python nmap_scanner.py
Results
Resolved python.com and gathered public IP information.

Observed Cloudflare masking backend server details.

Found open localhost ports:

5000/tcp (AirPlay/ControlCenter)

631/tcp (CUPS printing service)

Key Takeaways
Reverse proxies like Cloudflare help hide server details.

Open local services should be reviewed to reduce attack surface.

Scanning tools identify exposed services, but manual analysis is still important.
