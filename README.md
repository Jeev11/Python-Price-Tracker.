# Automated Price Tracker Bot 🤖

A Python automation script that monitors product prices on e-commerce websites and triggers instant email notifications when prices drop below a user-defined threshold.

## 🚀 Features
- **Real-Time Scraping:** Fetches live product data using `requests`.
- **HTML Parsing:** Extracts precise pricing information using `BeautifulSoup4`.
- **Automated Alerts:** Connects to Gmail's SMTP server to send instant notifications to the user.
- **Rate Limiting:** Includes sleep timers to prevent IP blocking by target servers.

## 🛠️ Tech Stack
- **Python 3.x**
- **BeautifulSoup4** (Web Scraping)
- **Requests** (HTTP Library)
- **SMTPlib** (Email Automation)

## ⚙️ Configuration
**Default Setup:**
The script is currently configured to test on `books.toscrape.com` (a sandbox environment) to ensure it works out-of-the-box without blocking.

**To Track Real Sites (Amazon/Flipkart):**
1. Update `TARGET_URL` in `price_tracker.py`.
2. Update the CSS Selector class to match the specific website's price element.

## 💻 How to Run
1. Install dependencies:
   pip install requests beautifulsoup4
   
2. Update EMAIL_ADDRESS and EMAIL_PASSWORD (App Password) in the script.

3. Run the bot:
   python price_tracker.py
