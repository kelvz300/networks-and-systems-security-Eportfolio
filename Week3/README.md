# Week 03: Password Strength Analyzer and SHA-256 Hashing Demo

## 1. Lab Overview & Architecture
In this seminar, I built a modular Python authentication toolkit demonstrating how applications evaluate credential resilience at registration and transform plaintext passwords into one-way cryptographic digests using SHA-256.

### Core Components
* **`password_checker.py`:** Implements the `analyze_password()` engine, scoring candidate passwords out of 100 based on length, character-set diversity (uppercase, lowercase, digits, special characters), Shannon entropy, and common-password checks, while returning targeted security recommendations.
* **`main.py`:** Interactive CLI driver that prompts for test passwords, invokes `analyze_password()`, and outputs strength ratings alongside actionable remediation advice.
* **`hashing_demo.py`:** Demonstrates deterministic SHA-256 cryptographic hashing via Python's built-in `hashlib` library, highlighting fixed 256-bit (64-hex-character) digest lengths and the avalanche effect across minor input changes.

---

## 2. How to Run
```bash
# Run the interactive password strength analyzer
python main.py

# Run the SHA-256 cryptographic hashing demonstration
python hashing_demo.py
