# 📚 Telegram Bot Cookbook

> A collection of ready-to-use patterns and examples for building Telegram bots with **aiogram 3.x**

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![aiogram](https://img.shields.io/badge/aiogram-3.x-blue.svg)](https://aiogram.dev)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/stonexy/telegram-bot-cookbook?style=social)](https://github.com/stonexy/telegram-bot-cookbook)

---

## 🗂️ Contents

| Example | Description |
|--------|-------------|
| [📄 Pagination](./pagination/) | Inline keyboard pagination for long lists |
| [🔄 FSM](./fsm/) | Finite State Machine — forms, registration, surveys |
| [🛡️ Middlewares](./middlewares/) | Anti-spam, logging, auth middleware |
| [⌨️ Keyboards](./keyboards/) | Reply, Inline, Dynamic keyboards |
| [⏰ Scheduling](./scheduling/) | Scheduled messages and broadcasts |

---

## 🚀 Quick Start

```bash
git clone https://github.com/stonexy/telegram-bot-cookbook.git
cd telegram-bot-cookbook
pip install -r requirements.txt
cp .env.example .env
# Add your BOT_TOKEN to .env
```

Then navigate to any example folder and run:
```bash
python bot.py
```

---

## 📦 Requirements

- Python 3.11+
- aiogram 3.x
- See `requirements.txt`

---

## 📖 Examples Overview

### 📄 Pagination
Paginate any list with inline buttons. Supports custom page size and dynamic content.

### 🔄 FSM (Finite State Machine)
Multi-step user flows: registration form, quiz, order form. Clean state management.

### 🛡️ Middlewares
- **Anti-spam** — rate limiting per user
- **Logging** — log every message to console/file
- **Auth** — restrict handlers to specific users

### ⌨️ Keyboards
All keyboard types with real examples:
- `ReplyKeyboardMarkup` — persistent bottom keyboard
- `InlineKeyboardMarkup` — inline buttons with callbacks
- `Dynamic keyboards` — built from database/list

### ⏰ Scheduling
Send scheduled messages using `apscheduler`:
- One-time reminders
- Daily broadcasts
- Cron-style jobs

---

## 🤝 Contributing

PRs welcome! If you have a pattern that's not covered — open an issue or submit a PR.

---

## 📄 License

MIT — free to use in personal and commercial projects.
