# Environment variables

The bot reads its settings from `MailBotX-src/.env`. Create this file by copying `MailBotX-src/.env.example` from the repository root:

```bash
cp MailBotX-src/.env.example MailBotX-src/.env
```

On Windows PowerShell, use:

```powershell
Copy-Item MailBotX-src/.env.example MailBotX-src/.env
```

Edit `MailBotX-src/.env` and replace the example values:

```env
BOT_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
CHAT_ID=YOUR_PRIVATE_TELEGRAM_CHAT_ID
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

| Variable | Description |
| --- | --- |
| `BOT_TOKEN` | Token for your Telegram bot. Keep it secret. |
| `CHAT_ID` | Your private Telegram chat ID. The bot uses it both as the notification destination and to authorize commands. |
| `EMAIL_ADDRESS` | Gmail address the bot checks for unread messages. |
| `EMAIL_PASSWORD` | Gmail app password used for IMAP login. |

Do not commit, publish, or share `.env`. The repository's `.gitignore` excludes `.env` files; `.env.example` is safe to commit because it contains placeholders only.

For the full setup sequence, see the [installation guide](installation.md).
