# StarLink Telegram Bot with License System

This is a StarLink session brute-force bot with a built-in license management system using phone numbers as keys.

## Features
- **Phone Number as Key:** Users register their phone number, and Admin grants access.
- **Admin Commands:** Add/Remove keys with specific durations (1 day, 7 days, 30 days, etc.).
- **Termux Compatible:** Optimized to run on Termux and other environments.

## Setup Instructions (Termux)

1. **Install Python and Dependencies:**
   ```bash
   pkg update && pkg upgrade
   pkg install python python-pip opencv libjpeg-turbo libpng
   ```

2. **Clone the Repository:**
   ```bash
   git clone <your-repo-url>
   cd <repo-folder>
   ```

3. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configuration:**
   Edit `bot_with_license.py` and set your `BOT_TOKEN` and `ADMIN_ID`.

5. **Run the Bot:**
   ```bash
   python bot_with_license.py
   ```

## Admin Commands
- `/addkey <phone> <days>` - Grant access to a phone number.
- `/remkey <phone>` - Remove access.

## User Commands
- `/register <phone>` - Register phone number.
- `/status` - Check remaining time.
- `/start` - Main menu.
