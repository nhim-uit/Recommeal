import smtplib
import os
from send_meal import pick_meal
from datetime import datetime
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()


my_email = os.getenv('MY_EMAIL')
my_password = os.getenv('EMAIL_PASSWORD')
receiver_email = os.getenv('RECEIVER_EMAIL')

now = datetime.now()
meal = ""

if now.hour == 7:
    meal = "breakfast"
elif now.hour == 12:
    meal = "lunch"
elif now.hour == 21:
    meal = "dinner"


msg = EmailMessage()
msg["Subject"] = f"Hello, it's time to have {meal} 😁❤️"
msg["From"] = my_email
msg["To"] = receiver_email

msg.set_content(f"It's time for {pick_meal(meal)}", charset="utf-8")

with smtplib.SMTP('smtp.gmail.com', port=587, timeout=20) as connection:
    connection.starttls()
    connection.login(user=my_email, password=my_password)
    connection.send_message(msg)

print("Email sent successfully!")