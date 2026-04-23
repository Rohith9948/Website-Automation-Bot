# Selenium Website Automation Bot - TODO Steps

## Phase 1: Setup
- [x] 1. Create virtual environment: python -m venv venv
- [x] 2. Create requirements.txt and install deps: pip install -r requirements.txt

## Phase 2: Configuration & Utils
- [x] 3. Create .env and config.py for settings (Chrome, demo site: https://the-internet.herokuapp.com/login, search query).
- [x] 4. Create utils/logger.py for logging.

## Phase 3: Core Bot
- [x] 5. Create bot/main.py: Open browser, login to demo site, search/extract data (titles, etc.), screenshots, error handling.

## Phase 4: Testing
- [x] 6. Create tests/test_bot.py with pytest.

## Phase 5: Docs
- [x] 7. Create README.md with setup/run instructions.
- [x] 8. Create .gitignore.

## Run Commands After Setup
- venv\\Scripts\\activate  (Windows)
- pip install -r requirements.txt
- python bot/main.py
- pytest tests/
