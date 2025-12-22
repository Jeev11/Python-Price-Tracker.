📉 Amazon Price Tracker with Email Alerts

A robust Python automation tool that tracks product prices on Amazon.in and sends you an email notification when the price drops below your set budget.

🚀 Features

1. **Automated Tracking:** Runs continuously in the background to check prices at set intervals.
2. **Email Notifications:** Sends an instant alert via Gmail when your target price is met.
3. **Anti-Bot Detection:** Uses custom HTTP headers to mimic a real browser and bypass Amazon's basic anti-scraping blocks.
4. **Smart Parsing:** Automatically cleans up currency symbols (₹) and formatting (commas) for accurate price comparisons.
5. **Budget Comparison:** Calculates the difference between the current price and your budget.

 🛠️ Tech Stack

1. **Python 3.x**
2. **BeautifulSoup4** (Web Scraping)
3. **Requests** (HTTP Requests)
4. **smtplib** (Email Automation - Standard Library)
5. **time** (Scheduling - Standard Library)

📋 Prerequisites

Before running the script, you need:

1. **Python** installed on your system.
2. A **Google Account** with "2-Step Verification" enabled.
3. An **App Password** from Google (NOT your regular Gmail password).

### How to get a Google App Password:

1. Go to your [Google Account Security Settings](https://myaccount.google.com/security).
2. Enable **2-Step Verification**.
3. Search for **"App Passwords"**.
4. Create a new app password (name it "Price Tracker").
5. Copy the 16-character code generated.

⚙️ Setup & Installation

1. **Clone the Repository**

2. **Install Dependencies**
   Run this command in the cmd.
   
   pip install requests beautifulsoup4

4. **Configuration**

   Fill the required data to your intrests.
   
   1. Amazon link
   2. Email Id
   3. The 16 digit Password
   4. Your Budget
   5. The waiting time-period

## 🏃 Usage

Run the script on VSCode:
   1. Open the code in VSCode.
   2. Open new Terminal
   3. Run this command
        python tracker.py

The script will:

1. Connect to Amazon.
2. Check the price.
3. Print the result in the terminal.
4. If the price is **lower** than your budget, it will send an email.
5. Sleep for the set duration and repeat.

## ⚠️ Important Notes

* **Amazon Blocking:** Amazon aggressively blocks bots. If you see a `503` error or "Title not found," try waiting a few hours or updating the `User-Agent` string in the `HEADERS` dictionary.
* **Currency Support:** This script is optimized for Amazon India (`amazon.in`) and the Rupee (`₹`) symbol.

## 📄 License

This project is open-source and available under the MIT License.
