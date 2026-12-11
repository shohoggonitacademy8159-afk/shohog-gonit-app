"""লেকচার শীটের Word ফাইল এনক্রিপ্ট করে ওয়েবসাইটে রাখা: src/lecture/pdf/<নাম>.docx → www/pdf/docx/<নাম>.bin (+ .chk)
শীটের চাবি = HMAC-SHA256(মূল চাবি, নাম); ফাইল = iv(12) + AES-256-GCM। মূল চাবি src/lecture/pdf/.docx_master এ (gitignored) — রিপোজিটরিতে যাবে না।
চালাও: python3 src/lecture/docx_pub.py lecture-h11-1A lecture-h11-1B ..."""
import os, sys, hmac, hashlib, secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MF = os.path.join(ROOT, 'src/lecture/pdf/.docx_master')
if not os.path.exists(MF): open(MF, 'w').write(secrets.token_hex(32))
master = bytes.fromhex(open(MF).read().strip())
OUT = os.path.join(ROOT, 'www/pdf/docx'); os.makedirs(OUT, exist_ok=True)
for name in sys.argv[1:]:
    key = hmac.new(master, name.encode(), hashlib.sha256).hexdigest()
    data = open(os.path.join(ROOT, 'src/lecture/pdf', name + '.docx'), 'rb').read()
    iv = secrets.token_bytes(12)
    open(os.path.join(OUT, name + '.bin'), 'wb').write(iv + AESGCM(bytes.fromhex(key)).encrypt(iv, data, None))
    open(os.path.join(OUT, name + '.chk'), 'w').write(hashlib.sha256(key.encode()).hexdigest()[:16])
    print(name, len(data) // 1024, 'KB')
