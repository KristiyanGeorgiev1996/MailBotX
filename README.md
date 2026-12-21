# MailBotX

📬 **Telegram Email Notifier** — a personal Python project that checks a Gmail inbox for unread messages and sends formatted notifications to a private Telegram chat.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue" alt="Python 3.10 or later" />
  <img src="https://img.shields.io/badge/Telegram-Bot-green" alt="Telegram bot" />
  <img src="https://img.shields.io/github/license/KristiyanGeorgiev1996/MailBotX" alt="MIT license" />
  <img src="https://img.shields.io/github/repo-size/KristiyanGeorgiev1996/MailBotX" alt="Repository size" />
  <img src="https://img.shields.io/github/stars/KristiyanGeorgiev1996/MailBotX" alt="GitHub stars" />
</p>

![MailBotX screenshot](Images/MailBotX-Image.png)

[Project documentation](https://kristiyangeorgiev1996.github.io/MailBotX/) · [Installation](docs/installation.md) · [Usage](docs/usage.md) · [Environment setup](docs/env.md)

## Features

- Checks Gmail for unread messages every 10 minutes over IMAP with SSL.
- Sends the sender, subject, received time, and a short text preview to Telegram.
- Formats notifications as HTML and includes a button that opens Gmail.
- Supports `/start`, `/stop`, `/status`, `/last`, `/stats`, `/test`, and `/menu` commands.
- Accepts commands only from the Telegram chat configured in `CHAT_ID`.
- Marks an email as read only after the Telegram API accepts the notification.
- Saves bot status, message counts, and the last successfully sent email in local JSON files.

## Repository structure

```text
MailBotX/
├── Images/
│   └── MailBotX-Image.png
├── MailBotX-src/
│   ├── .env.example
│   ├── README.md
│   ├── bot_status.json.example
│   ├── config.py
│   ├── gmail_service.py
│   ├── last_email.json.example
│   ├── main.py
│   ├── requirements.txt
│   ├── stats.json.example
│   └── telegram_bot.py
├── MailBotX-tests/
│   ├── README.md
│   ├── test_api_contract.py
│   ├── test_e2e.py
│   ├── test_negative.py
│   ├── test_regression.py
│   ├── test_unit.py
│   └── screenshots/
├── docs/
│   ├── README.md
│   ├── env.md
│   ├── index.md
│   ├── installation.md
│   ├── usage.md
│   └── screenshots/
├── .gitignore
└── LICENSE
```

## Installation and configuration

Follow the [installation guide](docs/installation.md). In short:

1. Clone the repository and create a Python virtual environment.
2. Install dependencies with `python -m pip install -r MailBotX-src/requirements.txt` from the repository root.
3. Copy `MailBotX-src/.env.example` to `MailBotX-src/.env` and set your Telegram and Gmail credentials.
4. Start the bot from its application directory:

   ```bash
   cd MailBotX-src
   python main.py
   ```

The bot writes its runtime JSON files into `MailBotX-src/`. These are generated local state and should not be committed.

See [Environment setup](docs/env.md) for variable descriptions and [Usage](docs/usage.md) for commands and behavior.

## Tests

Automated tests and their screenshots are in [`MailBotX-tests/`](MailBotX-tests/). See the [test suite README](MailBotX-tests/README.md) for details.

## Security

- Keep `MailBotX-src/.env` private. It contains the Telegram token and Gmail credentials.
- `CHAT_ID` is used as the authorized Telegram chat as well as the notification destination.
- Runtime JSON files include email metadata; do not share or commit them.

## License

This project is distributed under the [MIT License](LICENSE).

