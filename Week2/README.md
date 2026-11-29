Week 2: Foundations of Network Security — Hybrid Encryption

1. Lab Overview & Cryptographic Architecture
In this lab, I implemented a hybrid encryption client-server protocol in Python using the `cryptography` library and TCP sockets (`localhost:65432`). Hybrid encryption combines the strengths of asymmetric and symmetric cryptography:

1. **Key Generation (`generate_keys.py`):** Generates a 2048-bit RSA key pair (`public_exponent=65537`) and serializes the private key (PKCS#8 PEM) and public key (SubjectPublicKeyInfo PEM).
2. **Sender / Client (`sender.py`):**
   * Generates a fresh, cryptographically random 256-bit AES session key (`os.urandom(32)`) and 128-bit Initialization Vector (`os.urandom(16)`).
   * Encrypts the plaintext message symmetrically using **AES-256 in CFB mode**.
   * Encrypts the AES session key asymmetrically using the recipient's **RSA public key with OAEP padding (SHA-256)**.
   * Serializes the tuple `(encrypted_key, iv, encrypted_message)` and transmits it over a TCP socket.
3. **Receiver / Server (`receiver.py`):**
   * Listens on `127.0.0.1:65432`, receives the payload, decrypts the AES session key using `private_key.pem`, and uses that recovered AES key and IV to decrypt the original message.

---

## 2. How to Run & Proof of Execution

### Execution Steps
1. Generate the RSA key pair once: `python generate_keys.py`
2. Start the listening server in Terminal 1: `python receiver.py`
3. Run the client in Terminal 2: `python sender.py`

### Output Screenshot
<img width="452" height="262" alt="hybrid_encryption_output" src="https://github.com/user-attachments/assets/e02646bc-cf0a-42aa-bec3-f3948eac3ac2" />


* **Client Output (`sender.py`):** Confirmed key encryption and TCP transmission (`Encrypted message sent!`).
* **Server Output (`receiver.py`):** Accepted connection from `('127.0.0.1', 52313)`, unwrapped the RSA-encrypted AES key, and recovered the plaintext (`Decrypted message: Hello from the secure sender! This is confidential.`).

---

## 3. Critical Security Evaluation & Weekly Reflection

### Why Combine RSA and AES?
Pure asymmetric encryption (RSA) solves the key-distribution problem without requiring a pre-shared secret, but it is computationally slow and constrained in payload length by its key size (2048 bits minus OAEP padding overhead). Pure symmetric encryption (AES-256) is fast and handles arbitrary payload lengths, but requires a secure way to share the secret key first. Combining RSA-OAEP (to protect a single-use 32-byte AES key) with AES-256 (to encrypt the actual data) mirrors how real-world transport protocols like TLS achieve both secure key exchange and high performance.

### Security Limitations & Production Trade-Offs
While this prototype achieves **Confidentiality** against passive eavesdropping, evaluating it against real-world threat models highlights four important security limitations:
* **Lack of Integrity & Authenticity (No AEAD or Digital Signatures):** AES in `CFB` mode encrypts data without message authentication. An active man-in-the-middle (MitM) attacker could modify ciphertext bits in transit undetected, and the server has no cryptographic proof of the sender's identity. A production system would use Authenticated Encryption with Associated Data (**AES-GCM**) paired with digital signatures.
* **Insecure Deserialization (`pickle.loads`):** Using Python's `pickle` module to deserialize raw network bytes introduces a critical Remote Code Execution (RCE) vulnerability if an untrusted client sends a malicious payload. Safer alternatives include explicit binary framing (`struct`) or JSON with Base64-encoded fields.
* **Unauthenticated Key Distribution:** `sender.py` loads `public_key.pem` directly from disk without verifying ownership via X.509 certificates or a Public Key Infrastructure (PKI), leaving initial key distribution vulnerable to MitM key substitution.
* **Secret Management Hygiene:** `private_key.pem` is generated with `NoEncryption()` for local testing and excluded from version control so private key material is never exposed in a public repository.
