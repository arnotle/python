import socketio

SERVER_URL = "http://10.240.53.40:5000"

sio = socketio.Client()

@sio.event
def connect():
    print("Connected to server")

@sio.event
def disconnect():
    print("Disconnected from server")

@sio.on("remote_action")
def on_remote_action(data):
    import os
    action = data.get("action")
    folder_path = data.get("folder")
    print(f"Received action: {action}, folder: {folder_path}")

    if action == "ON":
        os.system("start notepad.exe")
    elif action == "OFF":
        os.system("taskkill /im notepad.exe")
    elif action == "OPEN_FOLDER" and folder_path:
        os.system(f'explorer "{folder_path}"')
    elif action == "CMD_ON":
        os.system("start cmd.exe")
    elif action == "CMD_OFF":
        os.system("taskkill /im cmd.exe")

sio.connect(SERVER_URL)
sio.wait()
