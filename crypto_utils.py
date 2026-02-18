import os
import hmac
import hashlib
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.backends import default_backend

# ------------------------------
# Generate AES Key
# ------------------------------

def generate_aes_key():
    return os.urandom(32)  # 256-bit key


# ------------------------------
# RSA Encrypt AES Key
# ------------------------------

def encrypt_key(public_key_path, aes_key):
    with open(public_key_path, "rb") as f:
        public_key = serialization.load_pem_public_key(
            f.read(),
            backend=default_backend()
        )

    encrypted_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return encrypted_key


# ------------------------------
# RSA Decrypt AES Key
# ------------------------------

def decrypt_key(private_key_path, encrypted_key):
    with open(private_key_path, "rb") as f:
        private_key = serialization.load_pem_private_key(
            f.read(),
            password=None,
            backend=default_backend()
        )

    decrypted_key = private_key.decrypt(
        encrypted_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return decrypted_key


# ------------------------------
# HMAC
# ------------------------------

def generate_hmac(key, data):
    return hmac.new(key, data, hashlib.sha256).digest()


def verify_hmac(key, data, received_hmac):
    calculated = generate_hmac(key, data)
    return hmac.compare_digest(calculated, received_hmac)
