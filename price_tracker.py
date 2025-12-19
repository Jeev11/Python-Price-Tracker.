import requests
from bs4 import BeautifulSoup
import smtplib
import time

# --- CONFIGURATION ---
# 1. The URL to track (Using a safe test site so you don't get blocked)
TARGET_URL = "http://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
# 2. The price you want to wait for
TARGET_PRICE = 60.00 
# 3. Your Email Details (Use App Password, not real password)
EMAIL_ADDRESS = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"

def check_price():
    print(f"Checking {TARGET_URL}...")
    
    try:
        # Step 1: Get the website data
        page = requests.get(TARGET_URL)
        soup = BeautifulSoup(page.content, 'html.parser')

        # Step 2: Find the price 
        # Note: If you switch to Amazon, change "price_color" to Amazon's class name
        price_text = soup.find(class_="price_color").get_text()
        
        # Step 3: Clean the data (Remove '£' or '$' and convert to number)
        # The site returns "£51.77", we need 51.77
        price_value = float(price_text.replace('£', '').replace('$', ''))

        print(f"Found Price: {price_value}")

        # Step 4: Compare
        if price_value < TARGET_PRICE:
            print("Price is low! Sending email...")
            send_mail(price_value)
        else:
            print("Price is still too high.")

    except Exception as e:
        print(f"Error fetching data: {e}")

def send_mail(price):
    try:
        # Connect to Gmail's Server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls() # Encrypt the connection
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)

        # Create the email
        subject = "Price Drop Alert!"
        body = f"Good news! The price dropped to {price}. Check it here: {TARGET_URL}"
        msg = f"Subject: {subject}\n\n{body}"

        # Send it
        server.sendmail(EMAIL_ADDRESS, EMAIL_ADDRESS, msg)
        print("EMAIL SENT SUCCESSFULLY!")
        
        server.quit()
    except Exception as e:
        print(f"Failed to send email: {e}")

# --- MAIN LOOP ---
if __name__ == "__main__":
    while True:
        check_price()
        # Wait for 60 seconds before checking again (to avoid getting banned)
        time.sleep(60)
