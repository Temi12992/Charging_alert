import time
import smtplib
from email.mime.text import MIMEText

# === Email Configuration ===
SENDER_EMAIL = "garar9774@gmail.com"
SENDER_PASSWORD = "rhbw psea vzve jzvt"
RECEIVER_EMAIL = "lateefayodele123@gmail.com"

# === Function to Send Email ===
def send_email(subject, body):
    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
        print(f"✅ Email sent: {subject}")
    except Exception as e:
        print(f"❌ Failed to send email: {e}")

# === Power Monitoring ===
ac_status_file = "/sys/class/power_supply/ADP1/online"
last_status = None

print("🔌 Monitoring AC power status...")

while True:
    try:
        with open(ac_status_file, "r") as f:
            status = f.read().strip()

        if status != last_status:
            if status == "1":
                send_email(
                    "Power Connected ⚡",
                    "Hello, your laptop has been plugged in.\nNepa don bring light ooo 💡"
                )
            elif status == "0":
                send_email(
                    "Power Disconnected ❌",
                    "Hello, your laptop has been unplugged.\nNepa don carry light 🕯️"
                )

            last_status = status  # Update last known state

    except Exception as e:
        print(f"Error reading AC status: {e}")

    time.sleep(5)  # Check every 5 seconds
