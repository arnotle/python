import qrcode
import os

# สร้างโฟลเดอร์ถ้ายังไม่มี
os.makedirs("qr_codes", exist_ok=True)

# URL ของ Server
url = "http://10.240.53.40:5000"

# สร้าง QR code
img = qrcode.make(url)
img.save("qr_codes/action_qr.png")
print("QR code saved at qr_codes/action_qr.png")
