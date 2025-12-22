import smtplib
import time
import requests
from bs4 import BeautifulSoup

# Give the Amazon Link here
TARGET_URL = "Link Here"

# Your Gmail
YOUR_EMAIL = "yourmail@gmail.com"
# App password generated from Google Account settings
YOUR_PASSWORD = "your 16 digit key"

# Mention your budget
TARGET_PRICE = Your Budget

# This Disguises the script (Headers)
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Referer": "https://www.amazon.in/",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "DNT": "1",
}

def send_email(product_title, final_price):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo() # Telling Hello to the server
    server.starttls() # Asking it to encrypt the message
    server.ehlo() # Restarting the conversation with the server

    try:
        server.login(YOUR_EMAIL, YOUR_PASSWORD) # Logging in to your Gmail
        subject = "Price Drop Alert!"
        body = f"The price of '{product_title}' has dropped to Rs. {final_price}."
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail(YOUR_EMAIL, YOUR_EMAIL, msg) # Sends mail to your mail. The first YOUR_EMAIL is the sender, second is the receiver
        print(" Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")
    finally:
        server.quit()

def check_price():
    print("Connecting to Amazon...")
    
    try:
        page = requests.get(TARGET_URL, headers=HEADERS)
        
        # Check is Amazon blocked us
        if page.status_code == 503:
            print(" BLOCKED: Amazon blocked this request (Status 503).")
            return

        soup = BeautifulSoup(page.content, 'html.parser')

        # Verify Product Title
        title = soup.find(id="productTitle")
        if title:
            print(f" Product Found: {title.get_text().strip()}.")
        else:
            print(" Warning: Title not found.")

        # Find Price (Amazon India usually uses 'a-price-whole')
        price_element = soup.find(class_="a-price-whole")

        if not price_element:
            print("Error: Could not find price element.")
            return

        # Extract text
        raw_text = price_element.get_text()
        # This includes the commas, dots and symbold in the 'a-price-whole' element
        
        #To remove commas, dots, and symbols
        clean_text = raw_text.replace(',', '').replace('.', '').replace('₹', '').strip()
        
        # Convert to number
        final_price = float(clean_text)
        print(f" Current Price: ₹{final_price}")

        print(f" Your Budget: ₹{TARGET_PRICE}")

        # Check if the price of the object is less than your budget
        if final_price <= TARGET_PRICE:
          print(f" The price: ₹{final_price}")

          # Call the send_email function to send the email
          send_email(title.get_text().strip(), final_price)
        
        else:
          diff = final_price - TARGET_PRICE
          print(f" The price is above your budget by: {diff}.")

    except Exception as e:
        print(f"Error: {e}")

# Run the tracker
if __name__ == "__main__":
    print("The Tracker has started. \n It checks the price every 2 hours. \n Press Ctrl+C to stop the tracker.")
    while True:
        check_price()

        time.sleep() # Enter the time you want it to wait in seconds
