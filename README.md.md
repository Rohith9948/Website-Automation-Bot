# Selenium Website Automation Bot 🕷️

## Overview
A robust Python Selenium bot that demonstrates best practices for web automation:
- Opens a demo website (the-internet.herokuapp.com)
- Automatically logs in with credentials from .env
- Navigates to Google, performs a search with configurable query
- Extracts top search result titles (data extraction)
- Takes screenshots at key steps
- Comprehensive logging to file and console
- Error handling and explicit waits
- Chrome browser with webdriver-manager (no manual driver download)

Tech: Selenium 4, pytest, webdriver-manager, dotenv, Pillow, logging.

## Quick Start
1. Activate virtual environment:
   ```
   venv\\Scripts\\activate
   ```
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. (Optional) Edit `.env` for custom site/query/headless.

4. Run the bot:
   ```
   python bot/main.py
   ```
   Or with venv Python:
   ```
   venv\\Scripts\\python.exe bot/main.py
   ```

5. View outputs:
   - Logs: `logs/bot_YYYYMMDD_HHMMSS.log`
   - Screenshots: `screenshots/*.png`

## Run Tests
```
pytest tests/ -v -s
```

## Customization
- Edit `.env`:
  ```
  SITE_URL=https://the-internet.herokuapp.com
  USERNAME=tomsmith
  PASSWORD=SuperSecretPassword!
  SEARCH_QUERY=Your Search Term
  HEADLESS=true  # Run without UI
  ```
- Extend `bot/main.py` for your site (locators, actions).

## Directory Structure
```
.
├── venv/                 # Virtual env (gitignored)
├── bot/
│   └── main.py          # Core automation script
├── utils/
│   └── logger.py        # Logging setup
├── tests/
│   └── test_bot.py      # Pytest suite
├── logs/                # Generated logs
├── screenshots/         # Generated screenshots
├── .env                 # Config (gitignored)
├── config.py            # Loads .env
├── requirements.txt     # Dependencies
├── README.md            # This file
└── TODO.md              # Progress tracker
```

## Troubleshooting
- ChromeDriver auto-downloads.
- If headless, no browser UI.
- Logs show details/errors.
- For other browsers, modify options/service.

Enjoy automating! 🚀
