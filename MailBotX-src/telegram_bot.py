import html
import json
import time

import requests

import config


def send_message(chat_id, message):
    url = f"https://api.telegram.org/bot{config.BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML",
    }

    try:
        response = requests.post(url, data=payload, timeout=15)
        response.raise_for_status()
        return response.json().get("ok", False)
    except Exception as error:
        # Do not log the exception text because the request URL contains the bot token.
        print("Telegram reply failed:", type(error).__name__)
        return False


def is_authorized_chat(chat_id):
    """Allow commands only from the configured owner chat."""
    return bool(config.CHAT_ID) and str(chat_id) == str(config.CHAT_ID)


def set_status(value):
    with open("bot_status.json", "w") as f:
        json.dump({"running": value}, f)


def get_status():
    try:
        with open("bot_status.json") as f:
            data = json.load(f)
        return data["running"]
    except (OSError, ValueError, KeyError, TypeError):
        return True


def get_stats():
    try:
        with open("stats.json") as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"processed": 0, "sent": 0, "ignored": 0}


def get_last_email():
    try:
        with open("last_email.json") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def handle_command(command, chat_id):
    if command == "/stop":
        set_status(False)
        send_message(chat_id, "⏸ Email notifications stopped")

    elif command == "/start":
        set_status(True)
        send_message(chat_id, "▶ Email notifications resumed")

    elif command == "/status":
        status = "ON" if get_status() else "OFF"
        message = f"""
📬 <b>Email notifier status</b>

Notifications: <b>{status}</b>
Check interval: {config.CHECK_INTERVAL // 60} minutes
"""
        send_message(chat_id, message)

    elif command == "/test":
        send_message(chat_id, "✅ Bot is working correctly")

    elif command == "/menu":
        message = """
📬 <b>Email Bot Menu</b>

/start – start notifications
/stop – stop notifications
/status – bot status
/test – test bot
/last – last email received
/stats – bot statistics
"""
        send_message(chat_id, message)

    elif command == "/last":
        email_data = get_last_email()

        if not email_data:
            send_message(chat_id, "No emails processed yet.")
            return

        sender = html.escape(str(email_data.get("from", "")))
        subject = html.escape(str(email_data.get("subject", "")))
        received_time = html.escape(str(email_data.get("time", "")))

        message = f"""
📧 <b>Last email</b>

👤 From:
{sender}

📌 Subject:
{subject}

⏰ Received:
{received_time}
"""
        send_message(chat_id, message)

    elif command == "/stats":
        stats = get_stats()
        message = f"""
📊 <b>Bot statistics</b>

Emails processed: {stats["processed"]}
Emails sent to Telegram: {stats["sent"]}
Ignored emails: {stats["ignored"]}
"""
        send_message(chat_id, message)


def run_bot():
    last_update_id = None

    while True:
        url = f"https://api.telegram.org/bot{config.BOT_TOKEN}/getUpdates"
        params = {"timeout": 15}

        if last_update_id is not None:
            params["offset"] = last_update_id + 1

        try:
            response = requests.get(url, params=params, timeout=20)
            response.raise_for_status()
            data = response.json()

            if not data.get("ok"):
                time.sleep(2)
                continue

            for result in data.get("result", []):
                update_id = result.get("update_id")

                if update_id is None:
                    continue

                if last_update_id is not None and update_id <= last_update_id:
                    continue

                message = result.get("message")

                if message:
                    chat_id = message["chat"]["id"]

                    if is_authorized_chat(chat_id):
                        text = message.get("text", "")
                        handle_command(text.strip(), chat_id)

                # Advance after handling or intentionally ignoring this update.
                last_update_id = update_id

        except Exception as error:
            # The request URL contains the bot token; avoid printing exception text.
            print("Telegram polling failed:", type(error).__name__)
            time.sleep(2)
