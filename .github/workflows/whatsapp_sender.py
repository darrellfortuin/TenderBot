import requests
import os

INSTANCE_ID = os.getenv("ULTRAMSG_INSTANCE_ID")
ULTRAMSG_TOKEN = os.getenv("ULTRAMSG_API_TOKEN")

def send_whatsapp(phone_number: str, message: str):
    url = f"https://api.ultramsg.com/{INSTANCE_ID}/messages/chat"

    payload = {
        "token": ULTRAMSG_TOKEN,
        "to": phone_number,
        "body": message,
    }

    response = requests.post(url, data=payload)
    print(f"[WhatsApp] Sent to {phone_number}: {response.text}")