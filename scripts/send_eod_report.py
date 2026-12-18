import json
import os
import smtplib
from datetime import datetime, timedelta, timezone
from email.mime.text import MIMEText

IST = timezone(timedelta(hours=5, minutes=30))
today_str = datetime.now(IST).strftime('%Y-%m-%d')

with open('data/crm-data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

tasks_today = [t for t in data.get('calendarTasks', []) if t.get('date') == today_str]
done = [t for t in tasks_today if str(t.get('status', '')).lower() == 'done']
pending = [t for t in tasks_today if str(t.get('status', '')).lower() not in ('done', 'work hold')]

lines = [
    f"Hi Kirti,",
    "",
    f"Here is your automated 9:30 PM IST End-of-Day SEO Work Report for {today_str}:",
    "",
    f"COMPLETED TODAY ({len(done)}):"
]
if done:
    for t in done:
        lines.append(f"- {t['task']} ({t['project']})")
else:
    lines.append("- No tasks marked Done today.")

lines.append("")
lines.append(f"PENDING TODAY ({len(pending)}):")
if pending:
    for t in pending:
        lines.append(f"- {t['task']} ({t['project']}) [{t['status']}]")
else:
    lines.append("- No pending tasks remaining for today!")

subject = (
    f"[PENDING ALERT] SEO EOD Report - {today_str} ({len(pending)} pending)"
    if pending else f"SEO EOD Work Report - {today_str} (All Done)"
)

gmail_user = os.environ['GMAIL_USER']
gmail_pass = os.environ['GMAIL_APP_PASSWORD']

msg = MIMEText("\n".join(lines), 'plain', 'utf-8')
msg['Subject'] = subject
msg['From'] = gmail_user
msg['To'] = 'kirti.mozwebmedia@gmail.com'

with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
    server.login(gmail_user, gmail_pass)
    server.send_message(msg)

print(f"Sent EOD report for {today_str} to kirti.mozwebmedia@gmail.com")
