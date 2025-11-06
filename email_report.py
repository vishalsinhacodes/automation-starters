import smtplib
import ssl
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from dotenv import load_dotenv

# Load credentials
load_dotenv()

SENDER = os.getenv("MAIL_SENDER")
APP_PASS = os.getenv("MAIL_APP_PASSWORD")
RECEIVER = os.getenv("MAIL_RECEIVER")

msg = MIMEMultipart("alternative")
msg["Subject"] = "Your Daily Automation Report"
msg["From"] = SENDER
msg["To"] = RECEIVER

text = """\
Hi Vishal,
This is your first automated Python email - sent using your own script!
"""

msg.attach(MIMEText(text, "plain"))

context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
    server.login(SENDER, APP_PASS)
    server.sendmail(SENDER, RECEIVER, msg.as_string())
    
print("Email sent successfully!")