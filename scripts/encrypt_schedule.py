"""Lock the family's team schedule so it can sit in this public repository.

Usage: python3 scripts/encrypt_schedule.py events.json PASSCODE
Reads a plain JSON file of upcoming events and writes schedule.enc.json, encrypted with
AES-256-GCM using a key derived from PASSCODE (PBKDF2-SHA256, 200,000 rounds).
The hub decrypts it in the browser with the same passcode, which is typed into the
hub's Settings on the tablet and never stored here. Never commit the plain events file."""
import base64, json, os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

src, passcode = sys.argv[1], sys.argv[2]
plain = open(src, "rb").read()
json.loads(plain)  # must be valid JSON
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=200_000).derive(passcode.encode())
data = AESGCM(key).encrypt(iv, plain, None)
b = lambda x: base64.b64encode(x).decode()
with open("schedule.enc.json", "w") as f:
    json.dump({"v": 1, "kdf": "PBKDF2-SHA256", "iter": 200000, "salt": b(salt), "iv": b(iv), "data": b(data)}, f)
print("Wrote schedule.enc.json")
