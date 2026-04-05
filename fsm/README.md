# 🔄 FSM — Finite State Machine

Multi-step user flows using aiogram's built-in FSM.

## Features
- Registration form (name, age, email)
- State-based input validation
- Cancel at any step
- Clean state management with `StatesGroup`

## Run
```bash
cd fsm
python bot.py
```

## Flow
```
/start
  → Enter your name: Pavel
  → Enter your age: 22
  → Enter your email: pavel@example.com
  → ✅ Registration complete!
```
