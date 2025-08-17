# client/client.py
from socketio import Client
import os

sio = Client()

# เชื่อมกับ server
sio.connect("http://SERVER_IP:5000")  # เปลี่ยน SERVER_IP เป็นเครื่อง server จริง

@sio.on("remote_action")
def on_action(data):
    action = data.get("action")
    folder = data.get("folder")
    
    if action == "OPEN_FOLDER" and folder:
        print(f"Opening folder: {folder}")
        os.system(f'explorer "{folder}"')  # Windows
    elif action == "ON":
        os.system("start notepad.exe")
    elif action == "OFF":
        os.system("taskkill /im notepad.exe")

sio.wait()
