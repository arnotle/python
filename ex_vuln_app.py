import os
from datetime import datetime
from cryptography.fernet import Fernet

SANDBOX = "sandbox"
KEY_FILE = os.path.join(SANDBOX, "key.key")
LOG_FILE = os.path.join(SANDBOX, "log.txt")

# --- สร้าง key สำหรับเข้ารหัส --- 
if not os.path.exists(KEY_FILE):
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as f:
        f.write(key)
else:
    with open(KEY_FILE, "rb") as f:
        key = f.read()

cipher = Fernet(key)

def log_action(action):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {action}\n")

# --- ฟังก์ชันเข้ารหัสไฟล์ ---
def encrypt_files():
    for filename in os.listdir(SANDBOX):
        path = os.path.join(SANDBOX, filename)
        if os.path.isfile(path) and filename not in ["log.txt", "key.key"]:
            with open(path, "rb") as f:
                data = f.read()
            encrypted = cipher.encrypt(data)
            with open(path, "wb") as f:
                f.write(encrypted)
            log_action(f"เข้ารหัส {filename}")
            print(f"เข้ารหัส {filename}")

# --- ฟังก์ชันถอดรหัสไฟล์ ---
def decrypt_files():
    for filename in os.listdir(SANDBOX):
        path = os.path.join(SANDBOX, filename)
        if os.path.isfile(path) and filename not in ["log.txt", "key.key"]:
            with open(path, "rb") as f:
                encrypted = f.read()
            decrypted = cipher.decrypt(encrypted)
            with open(path, "wb") as f:
                f.write(decrypted)
            log_action(f"ถอดรหัส {filename}")
            print(f"ถอดรหัส {filename}")

# --- ทดลองเข้ารหัสและถอดรหัส ---
encrypt_files()
# decrypt_files()  # ปิดไว้ก่อน หรือเปิดเมื่อต้องการกู้คืน

print("\nทดลองเข้ารหัสใน sandbox เสร็จสิ้น ดู log.txt เพื่อวิเคราะห์พฤติกรรม")
