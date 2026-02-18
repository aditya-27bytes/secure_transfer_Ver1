import socket
import os
import time
from colorama import Fore, init
from rich.console import Console
from rich.table import Table
from crypto_utils import decrypt_key, verify_hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

init(autoreset=True)
console = Console()

HOST = "127.0.0.1"
PORT = 5001

used_nonces = set()

def animate(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

console.print("\n[bold cyan]SERVER: Awaiting Secure Connection[/bold cyan]\n")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

conn, addr = server.accept()
console.print(f"[yellow]Connection received from {addr}[/yellow]")

# Receive AES key
encrypted_key = conn.recv(256)
aes_key = decrypt_key("keys/private_key.pem", encrypted_key)
animate(Fore.GREEN + "→ AES session key decrypted successfully")

# Receive packet
received_data = b""
while True:
    chunk = conn.recv(4096)
    if not chunk:
        break
    received_data += chunk

# Parse packet
session_nonce = received_data[:16]
timestamp = received_data[16:26].strip()
iv = received_data[26:42]
encrypted_data = received_data[42:-32]
received_hmac = received_data[-32:]

# Show packet breakdown
table = Table(title="SERVER Packet Breakdown")
table.add_column("Component")
table.add_column("Size (bytes)")

table.add_row("Nonce", str(len(session_nonce)))
table.add_row("Timestamp", str(len(timestamp)))
table.add_row("IV", str(len(iv)))
table.add_row("Encrypted File", str(len(encrypted_data)))
table.add_row("HMAC", str(len(received_hmac)))

console.print(table)

# Replay Check
if session_nonce in used_nonces:
    console.print("[bold red]Replay Attack Detected (Nonce Reused)[/bold red]")
    exit()

used_nonces.add(session_nonce)
animate(Fore.GREEN + "→ Nonce validated")

# Timestamp Check
current_time = int(time.time())
received_time = int(timestamp)

if abs(current_time - received_time) > 60:
    console.print("[bold red]Replay Attack Detected (Timestamp Invalid)[/bold red]")
    exit()

animate(Fore.GREEN + "→ Timestamp validated")

# HMAC Check
data_to_authenticate = session_nonce + timestamp + encrypted_data

if not verify_hmac(aes_key, data_to_authenticate, received_hmac):
    console.print("[bold red]Integrity Check Failed[/bold red]")
    exit()

animate(Fore.GREEN + "→ HMAC integrity verified")

# Decrypt file
cipher = Cipher(
    algorithms.AES(aes_key),
    modes.CFB(iv),
    backend=default_backend()
)
decryptor = cipher.decryptor()
decrypted_data = decryptor.update(encrypted_data) + decryptor.finalize()

os.makedirs("received_files", exist_ok=True)
with open("received_files/received.txt", "wb") as f:
    f.write(decrypted_data)

console.print("\n[bold cyan]SERVER: File Decrypted and Stored Successfully[/bold cyan]\n")

conn.close()
server.close()
