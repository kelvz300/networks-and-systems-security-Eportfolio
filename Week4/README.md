# Week 4: Malicious Software - Detection, Simulation and Countermeasures

## Lab Overview

In this week's lab, I investigated different types of malware, how they spread, and how they can be detected. To explore these concepts, I developed a set of Python programs that demonstrate common malware detection and defence techniques.

### 1. File Integrity Baseline Generator (`integrity_baseline.py`)

This program creates a baseline of trusted files by calculating a SHA-256 hash for each file in the `monitored_files` directory. The file name, hash value and timestamp are then stored in `baseline.csv`. This provides a reference point that can later be used to identify unauthorised changes.

### 2. Suspicious File Change Detector (`detect_changes.py`)

This tool compares the current file hashes against the original baseline. If a file has been modified, deleted or added, the program generates an alert. This simulates a basic file integrity monitoring system that could be used to detect malware activity or tampering.

### 3. Signature-Based Malware Scanner (`signature_scanner.py`)

I created a simple scanner that searches files for known suspicious code patterns using regular expressions. Examples include:

- `eval()`
- `exec()`
- `base64.b64decode()`
- `socket.connect()`
- `import os`

If any of these patterns are found, the scanner reports the line number and the matching code.

### 4. Worm Propagation Simulator (`worm_simulation.py`)

This program simulates the spread of a worm across a network of 100 hosts. I tested different scanning rates to observe how quickly infections spread.

Results showed that:

- With 2 scan attempts per host per step, the network became fully infected in 7 steps.
- With 4 scan attempts per host per step, the network became fully infected in 5 steps.

This demonstrated how increased scanning activity allows malware to spread more rapidly.

### 5. Defence-in-Depth Monitor (`defence_monitor.py`)

The final program combines multiple security layers into a single monitoring tool. It includes:

- File integrity monitoring
- Signature-based malware detection
- Network activity monitoring

Any suspicious activity detected is recorded in `security_alerts.log` together with a timestamp.

---

## 2. Proof of Execution

### File Integrity & Signature Detection (`detect_changes.py` & `signature_scanner.py`)
![File Integrity and Signature Scanner Output](./fim_signature_output.png)

* **Tamper Detection (`detect_changes.py`):** Flagged `[ALERT - MODIFIED] app.py hash mismatch!` after injecting code into `monitored_files/app.py`, while confirming `config.txt` and `notes.md` matched `baseline.csv`.
* **Signature Scanning (`signature_scanner.py`):** Pinpointed the exact injected line (`Line 2 | Pattern: 'import os' | Code: import os; os.system("whoami")`) inside `app.py`.

### Worm Propagation Comparison (`worm_simulation.py`)
![Worm Propagation Simulation Output](./worm_simulation_output.png)

* **2 Scan Attempts / Host / Step:** `1 -> 3 -> 9 -> 22 -> 51 -> 83 -> 98 -> 100` hosts (**7 steps** to 100% compromise).
* **4 Scan Attempts / Host / Step:** `1 -> 5 -> 20 -> 62 -> 99 -> 100` hosts (**5 steps** to 100% compromise).

### Layered Defence-in-Depth Monitor (`defence_monitor.py`)
![Layered Defence Monitor Output](./defence_monitor_output.png)

* **Unified Alerting:** Correlated host-level integrity tampering (`HOST-FIM ALERT`), static signature detection (`HOST-SIG ALERT`), and outbound scan-rate anomalies (`NET-ANOMALY ALERT` on `10.0.1.27` with 42 outbound connections), writing all events with UTC timestamps to `security_alerts.log`.

### Malware Signature Detection

The signature scanner correctly identified suspicious code patterns within test files and reported the relevant line numbers. This demonstrated how signature-based detection can be used to identify known malicious behaviours.

### Worm Simulation Results

The simulation showed that a higher scan rate resulted in a significantly faster infection rate across the network. This highlights how worm propagation can accelerate rapidly when more hosts are scanned per cycle.

### Reflection

This lab helped me understand the relationship between malware behaviour and defensive security controls. By implementing the tools myself, I gained practical experience of file integrity monitoring, signature-based detection, network simulation and layered security. The exercise also showed that relying on a single security control is often insufficient, which is why defence-in-depth remains an important principle in cybersecurity.
