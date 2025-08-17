from flask import Flask, render_template
from flask_socketio import SocketIO
import os

app = Flask(__name__)
socketio = SocketIO(app)

@app.route("/")
def index():
    return render_template("index.html")

# รับคำสั่งจาก client แล้วสั่ง action
@socketio.on("remote_action")
def handle_remote(data):
    action = data.get("action")
    folder_path = data.get("folder")
    print(f"Received action: {action}, folder: {folder_path}")

    if action == "ON":
        os.system("start notepad.exe")           # เปิด Notepad
    elif action == "OFF":
        os.system("taskkill /im notepad.exe")   # ปิด Notepad
    elif action == "OPEN_FOLDER" and folder_path:
        os.system(f'explorer "{folder_path}"')  # เปิดโฟลเดอร์
    elif action == "CMD_ON":
        os.system("start cmd.exe")              # เปิด CMD
    elif action == "CMD_OFF":
        os.system("taskkill /im cmd.exe")      # ปิด CMD

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)
