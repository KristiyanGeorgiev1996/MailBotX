# MailBotX

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Telegram](https://img.shields.io/badge/Telegram-Bot-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

MailBotX is a personal Telegram email notifier. It checks a Gmail inbox for unread messages and sends a formatted notification to a configured Telegram chat.

For installation and setup, use the repository's [installation guide](../docs/installation.md) and [environment variable guide](../docs/env.md). This application lives in `MailBotX-src/`, and its runtime dependencies are listed in `requirements.txt` in this folder.

## Features

- Checks Gmail for unread (`UNSEEN`) messages every 10 minutes.
- Sends the sender, subject, time, and a short text preview to Telegram.
- Escapes HTML-sensitive characters before sending formatted messages.
- Adds a button that opens Gmail.
- Marks a message as read only after Telegram accepts the notification.
- Stores the last successfully sent email and basic statistics in local JSON files.
- Lets the owner pause or resume notifications and inspect status, the last email, and statistics through Telegram commands.

## Telegram commands

| Command | Description |
| --- | --- |
| `/start` | Resume email notifications |
| `/stop` | Pause email notifications |
| `/status` | Show notification status and check interval |
| `/last` | Show the last email sent to Telegram |
| `/stats` | Show email statistics |
| `/test` | Send a test message |
| `/menu` | Display the command list |

Commands are accepted only from the Telegram chat configured in `CHAT_ID` in `MailBotX-src/.env`.

## Run the application

From the repository root, install the dependencies and create the environment file as described in the [installation guide](../docs/installation.md). Then start the bot:

```bash
cd MailBotX-src
python main.py
```

Keep the terminal open while the bot is running. Press `Ctrl+C` to stop it.

## Configuration

Copy `.env.example` to `.env` inside `MailBotX-src/` and enter your Telegram token, private chat ID, Gmail address, and Gmail app password. Never commit or share `.env`.

## Runtime data

The bot creates `bot_status.json`, `stats.json`, and `last_email.json` in its current working directory. These files contain local state; `last_email.json` includes the most recent sender and subject. Do not commit or share these runtime files.

## Tests

The tests are kept in the separate `MailBotX-tests/` folder. See the [test suite README](../MailBotX-tests/READMe.md) for test setup and execution instructions.

## License

This project is distributed under the [MIT License](../LICENSE).
