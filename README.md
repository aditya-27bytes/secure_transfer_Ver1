# 🔐 Secure Hybrid File Transfer Protocol

A secure file transfer implementation built from scratch using hybrid cryptography principles.

This project demonstrates how modern secure communication protocols (like TLS conceptually) work under the hood using:

- 🔑 RSA-2048 for secure session key exchange
- 🔒 AES-256 (CFB mode) for file encryption
- 🛡 HMAC-SHA256 for integrity verification
- 🔁 Nonce + Timestamp for replay attack prevention
- 🔐 Encrypt-then-MAC secure protocol design
- 🎨 Animated terminal visualization of protocol flow

---

## 🧠 Project Overview

This system establishes a secure communication channel between a client and server using:

1. Asymmetric encryption for key exchange
2. Symmetric encryption for data transfer
3. Message authentication codes for integrity
4. Replay attack protection mechanisms

The protocol is implemented using raw TCP sockets and Python’s `cryptography` library.

---

## 🏗️ Secure Protocol Architecture

### 🔄 Handshake Flow

1. Client generates AES session key
2. AES key encrypted using server’s RSA public key
3. Server decrypts AES key using private key
4. Secure session established

### 🔐 Secure Data Transfer

1. Client encrypts file using AES-256
2. Client generates HMAC over (nonce + timestamp + ciphertext)
3. Server verifies:
   - Nonce uniqueness
   - Timestamp validity
   - HMAC integrity
4. Server decrypts file only after verification passes

---

## 📦 Packet Structure

[ Nonce (16 bytes) ]
[ Timestamp (10 bytes) ]
[ IV (16 bytes) ]
[ Encrypted File Data ]
[ HMAC (32 bytes) ]


---

## 🛡 Security Features Implemented

| Feature | Protection Provided |
|----------|----------------------|
| RSA Key Exchange | Secure session key sharing |
| AES-256 Encryption | Confidentiality |
| HMAC-SHA256 | Integrity protection |
| Encrypt-then-MAC | Secure protocol construction |
| Nonce Tracking | Replay attack prevention |
| Timestamp Validation | Expired message rejection |

---

## 🎨 Visual Demonstration

The project includes:

- Animated protocol step visualization
- Packet structure breakdown tables
- Color-coded security phase output
- Live integrity & replay validation display

This makes it suitable for both learning and demonstration purposes.

---

## 🛠 Tech Stack

- Python 3
- Cryptography library
- Socket programming
- Rich (terminal visualization)
- Colorama (colored animated output)

---

## 🚀 Installation & Usage

### 1️⃣ Clone Repository

git clone https://github.com/YOUR_USERNAME/secure-hybrid-file-transfer.git
cd secure-hybrid-file-transfer


### 2️⃣ Create Virtual Environment

python3 -m venv venv
source venv/bin/activate


### 3️⃣ Install Dependencies

pip install cryptography colorama rich


### 4️⃣ Generate RSA Keys

python generate_keys.py


### 5️⃣ Start Server

python server.py


### 6️⃣ Run Client

python client.py


---

## ⚠️ Important Notes

- This project is built for educational and demonstration purposes.
- The private RSA key is excluded from version control.
- Do not expose private keys publicly.
- Not intended for production deployment.

---

## 📚 Concepts Demonstrated

- Hybrid cryptography
- Secure session establishment
- Encrypt-then-MAC protocol design
- Replay attack mitigation
- Secure packet framing
- Practical cryptographic implementation
- Protocol visualization for debugging

---

## 👨‍💻 Author

**Aditya Chougale**  
Cybersecurity & Security Engineering Enthusiast

---

## ⭐ Future Improvements

- Mutual authentication
- Certificate-based trust model
- Multi-client threading support
- Secure protocol framing with length-prefix headers
- Web-based protocol visualization dashboard
