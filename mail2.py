import os
import re
import argparse
import smtplib
from email.message import EmailMessage

parser = argparse.ArgumentParser(description="Send an email through Mailtrap SMTP.")
parser.add_argument("--to", required=True, help="Recipient email address(es), comma or semicolon separated")
parser.add_argument("--cc", default="", help="CC email address(es), comma or semicolon separated")
parser.add_argument("--bcc", default="", help="BCC email address(es), comma or semicolon separated")
parser.add_argument("--subject", default="You are awesome!", help="Email subject")
parser.add_argument("--body", default="Congrats for sending test email with Mailtrap SMTP!", help="Email body")
parser.add_argument("--sender", default="abhisheks780068@gmail.com", help="Sender email address")
parser.add_argument("--mailtrap-user", default=None, help="Mailtrap SMTP username")
parser.add_argument("--mailtrap-pass", default=None, help="Mailtrap SMTP password")
args = parser.parse_args()

recipients = [addr.strip() for addr in re.split(r"[;,]", args.to) if addr.strip()]
cc_recipients = [addr.strip() for addr in re.split(r"[;,]", args.cc) if addr.strip()]
bcc_recipients = [addr.strip() for addr in re.split(r"[;,]", args.bcc) if addr.strip()]

msg = EmailMessage()
msg["Subject"] = "trest"
msg["From"] = "anuragsharama600@gmail.com"
msg["To"] = "abhisheksingh780068@gmail.com"
if cc_recipients:
    msg["Cc"] = ", ".join(cc_recipients)
msg.set_content(args.body)

smtp_server = os.getenv("MAILTRAP_SMTP_SERVER", "smtp.mailtrap.io")
smtp_port = int(os.getenv("MAILTRAP_SMTP_PORT", "2525"))
smtp_username = args.mailtrap_user or os.getenv("MAILTRAP_USER")
smtp_password = args.mailtrap_pass or os.getenv("MAILTRAP_PASS")

if not smtp_username or not smtp_password:
    parser.error("Mailtrap SMTP credentials are required via MAILTRAP_USER/MAILTRAP_PASS env vars or --mailtrap-user/--mailtrap-pass")

all_recipients = recipients + cc_recipients + bcc_recipients

with smtplib.SMTP(smtp_server, smtp_port) as server:
    server.starttls()
    server.login(smtp_username, smtp_password)
    server.send_message(msg, to_addrs=all_recipients)

print(f"Email sent successfully via Mailtrap to: {msg['To']}")