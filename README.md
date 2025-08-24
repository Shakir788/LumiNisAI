# LumiNis AI — Ready to Use (Flask)

A small Flask app with a clean, mobile-friendly chat UI that talks to OpenRouter models.

## Quick Start

```bash
# 1) Create & activate a virtualenv (recommended)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

# 2) Install deps
pip install -r requirements.txt

# 3) (Already filled) .env contains OPENROUTER_API_KEY. Rotate if you want.
# If you change the port, also update OPENROUTER_SITE_URL.

# 4) Run
python main.py
```

Open http://127.0.0.1:8080

## Notes
- UI mimics a modern chat (bubbles, avatars, auto-scroll, enter-to-send).
- Multilingual persona tuned for Arabic/Hinglish/English.
- Safe fallback chain of models: Mistral free first, then others if you add them.
- To replace the logo, put your file at `static/logo.png` (512x512 works great).
