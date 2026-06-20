import smtplib
import os
from email.message import EmailMessage

# Load from .env if available
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

SENDER_EMAIL    = os.environ.get("SENDER_EMAIL", "")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD", "")
ROAD_DEPT_EMAIL = os.environ.get("ROAD_DEPT_EMAIL", "")

msg = EmailMessage()
msg['Subject'] = "InfraVision Email Test"
msg['From'] = SENDER_EMAIL
msg['To'] = ROAD_DEPT_EMAIL
msg.set_content("If you receive this, your Python SMTP is working perfectly!")

try:
    print("Attempting to connect to Gmail...")
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
        smtp.send_message(msg)
    print("✅ SUCCESS! Check your inbox.")
except Exception as e:
    print(f"❌ FAILED! Here is the exact error: {e}")