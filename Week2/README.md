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


