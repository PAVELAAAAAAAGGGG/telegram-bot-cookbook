# 🛡️ Middlewares

Reusable middlewares for aiogram 3.x bots.

## Included
- **AntiSpam** — rate limit users (1 message per N seconds)
- **Logging** — log every incoming message
- **Auth** — whitelist-based access control

## Run
```bash
cd middlewares
python bot.py
```

## Usage
```python
dp.message.middleware(AntiSpamMiddleware(rate=1.5))
dp.message.middleware(LoggingMiddleware())
dp.message.middleware(AuthMiddleware(allowed_ids=[123456789]))
```
