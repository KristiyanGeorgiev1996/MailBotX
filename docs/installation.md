# Installation

This guide installs MailBotX from the repository root. The application and its runtime requirements are in `MailBotX-src/`.

## Requirements

- Python 3.10 or later
- A Telegram bot token
- A private Telegram chat ID
- A Gmail address and an app password

## 1. Clone the repository

```bash
git clone https://github.com/KristiyanGeorgiev1996/MailBotX.git
cd MailBotX
```

## 2. Create and activate a virtual environment

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, you can use Command Prompt instead:

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

### Linux or macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 3. Install the application dependencies

Run this command from the repository root:

```bash
python -m pip install -r MailBotX-src/requirements.txt
```

## 4. Create and configure the `.env` file

Copy the example file into the application folder.

### Windows PowerShell

```powershell
Copy-Item MailBotX-src/.env.example MailBotX-src/.env
notepad MailBotX-src/.env
```

### Linux or macOS

```bash
cp MailBotX-src/.env.example MailBotX-src/.env
nano MailBotX-src/.env
```

Set these values in `MailBotX-src/.env`:

| Variable | Value |
| --- | --- |
| `BOT_TOKEN` | Token for your Telegram bot |
| `CHAT_ID` | Your private Telegram chat ID. The bot accepts commands only from this chat. |
| `EMAIL_ADDRESS` | Gmail address to monitor |
| `EMAIL_PASSWORD` | Gmail app password |

Keep the `.env` file private. Do not commit it or share its contents. The repository ignores `.env` files; `.env.example` contains placeholders only.

## 5. Start the bot

Change to the application folder before starting it. The bot reads `.env` and writes its JSON state files relative to the current folder.

```bash
cd MailBotX-src
python main.py
```

On some systems, use `python3 main.py` instead of `python main.py`.

Leave the process running while you want to receive notifications. To stop it, press `Ctrl+C` in the terminal.

## Runtime files

The bot creates these files in `MailBotX-src/` while it runs:

- `bot_status.json` — whether email notifications are enabled;
- `stats.json` — counts of processed and sent emails;
- `last_email.json` — sender, subject, and time for the most recent email.

These are local state files, not configuration files. Do not commit them if they contain personal email information.
