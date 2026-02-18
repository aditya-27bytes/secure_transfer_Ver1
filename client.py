import socket
import os
import time
from colorama import Fore, init
from rich.console import Console
from rich.table import Table
from crypto_utils import generate_aes_key, encrypt_key, generate_hmac
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

init(autoreset=True)
console = Console()

HOST = "127.0.0.1"
PORT = 5001

def animate(text):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(0.02)
    print()

console.print("\n[bold cyan]CLIENT: Starting Secure Session[/bold cyan]\n")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

# Step 1 – AES Key
aes_key = generate_aes_key()
animate(Fore.YELLOW + "→ AES session key generated")

# Step 2 – RSA Encryption
encrypted_key = encrypt_key("keys/public_key.pem", aes_key)
client.sendall(encrypted_key)
animate(Fore.GREEN + "→ AES key encrypted with RSA and sent to server")

# Step 3 – Nonce & Timestamp
session_nonce = os.urandom(16)
timestamp = str(int(time.time())).encode().ljust(10, b' ')
animate(Fore.YELLOW + "→ Nonce and Timestamp created")

# Step 4 – File Load
with open("testfile.txt", "rb") as f:
    file_data = f.read()
animate(Fore.YELLOW + "→ File loaded into memory")

# Step 5 – AES Encrypt
iv = os.urandom(16)
cipher = Cipher(
    algorithms.AES(aes_key),
    modes.CFB(iv),
    backend=default_backend()
)
encryptor = cipher.encryptor()
encrypted_data = encryptor.update(file_data) + encryptor.finalize()
animate(Fore.GREEN + "→ File encrypted using AES")

# Step 6 – HMAC
data_to_authenticate = session_nonce + timestamp + encrypted_data
file_hmac = generate_hmac(aes_key, data_to_authenticate)
animate(Fore.GREEN + "→ HMAC generated for integrity")

# Show Packet Breakdown
table = Table(title="CLIENT Packet Structure")
table.add_column("Component")
table.add_column("Size (bytes)")

table.add_row("Nonce", str(len(session_nonce)))
table.add_row("Timestamp", str(len(timestamp)))
table.add_row("IV", str(len(iv)))
table.add_row("Encrypted File", str(len(encrypted_data)))
table.add_row("HMAC", str(len(file_hmac)))

console.print(table)

# Send Everything
client.sendall(session_nonce + timestamp + iv + encrypted_data + file_hmac)

console.print("\n[bold cyan]CLIENT: Secure Transmission Complete[/bold cyan]\n")

client.close()
