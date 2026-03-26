import requests
from bs4 import BeautifulSoup
import json
import os
from whatsapp_sender import send_whatsapp

STATE_FILE = "state.json"

SANPARKS_URL = "https://www.sanparks.org/corporate/tenders?type=tender"
SARS_URL = "https://www.sars.gov.za/tender/rfp04-2025-rfp-04-2025-network-carrier-and-infrastructure-services/"

SANPARKS_RECIPIENTS = [
    "27xxxxxxxxx",
    "27xxxxxxxxx",
    "27xxxxxxxxx",
]

SARS_RECIPIENTS = [
    "27xxxxxxxxx",
    "27xxxxxxxxx",
    "27xxxxxxxxx",
]

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"sanparks": "", "sars": ""}
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

def scrape(url):
    try:
        r = requests.get(url, timeout=15)
        soup = BeautifulSoup(r.text, "html.parser")
        return soup.get_text(" ", strip=True)
    except Exception as e:
        return f"ERROR: {e}"

def notify_group(message, group):
    for number in group:
        send_whatsapp(number, message)

def main():
    old = load_state()

    sanparks_data = scrape(SANPARKS_URL)
    sars_data = scrape(SARS_URL)

    new = {
        "sanparks": sanparks_data,
        "sars": sars_data,
    }

    if new["sanparks"] != old["sanparks"]:
        notify_group("SANPARKS TENDER UPDATE DETECTED", SANPARKS_RECIPIENTS)

    if new["sars"] != old["sars"]:
        notify_group("SARS RFP UPDATE DETECTED", SARS_RECIPIENTS)

    save_state(new)

if __name__ == "__main__":
    main()