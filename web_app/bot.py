import requests
import time


TELEGRAM_TOKEN = "HERE YOUR TELEGRA TOKEN"
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"


MODEL_API_URL =  "HERE YOUR API PUBLIC URL/chat"



def get_updates(offset=None):
    url = f"{TELEGRAM_API_URL}/getUpdates"
    params = {"timeout": 5, "offset": offset}
    response = requests.get(url, params=params)
    return response.json()


def send_message(chat_id, text):
    url = f"{TELEGRAM_API_URL}/sendMessage"
    payload = {"chat_id": chat_id, "text": text}
    requests.post(url, json=payload)


def ask_model(prompt):
    try:
        res = requests.post(MODEL_API_URL, json={"prompt": prompt})
        return res.json().get("response", "No response from the model.")
    except Exception as e:
        return f"Connection error with the model.: {str(e)}"

def main():
    print(" Telegram bot is up and running...")
    offset = None
    while True:
        updates = get_updates(offset)
        for update in updates.get("result", []):
            offset = update["update_id"] + 1
            message = update.get("message")
            if message:
                chat_id = message["chat"]["id"]
                text = message.get("text", "")
                if text:
                    reply = ask_model(text)
                    send_message(chat_id, reply)
        time.sleep(1)

if __name__ == "__main__":
    main()
