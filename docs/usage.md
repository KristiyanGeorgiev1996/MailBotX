# Usage

## Start the bot

From the repository root, enter the application folder and run the bot:

```bash
cd MailBotX-src
python main.py
```

If your system uses `python3`, run `python3 main.py` instead. Keep the terminal open while the bot is running. Press `Ctrl+C` to stop it.

The bot checks Gmail every 10 minutes for unread messages. It sends a notification to the configured Telegram chat and marks the email as read only after Telegram accepts the notification. If sending fails, the email stays unread so the bot can try again on a later check.

## Telegram commands

| Command | Description |
| --- | --- |
| `/start` | Resume email notifications |
| `/stop` | Pause email notifications |
| `/status` | Show whether notifications are on or off |
| `/last` | Show the most recently sent email's sender, subject, and time |
| `/stats` | Show processed, sent, and ignored email counts |
| `/test` | Send a test message to Telegram |
| `/menu` | Show the command list |

Commands are accepted only from the Telegram chat whose ID is set in `CHAT_ID` in `MailBotX-src/.env`. Keep this as your private chat ID; other chats will be ignored.

## Runtime files

While running from `MailBotX-src/`, the bot creates local JSON files to store its status, statistics, and most recent email. These files are generated data, not source code. Avoid sharing them because the last-email file contains sender and subject information.

For setup instructions, see the [installation guide](installation.md) and [environment variable guide](env.md).
