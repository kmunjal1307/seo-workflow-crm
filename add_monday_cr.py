import json
from datetime import datetime, timedelta, timezone

IST = timezone(timedelta(hours=5, minutes=30))
now = datetime.now(IST)
mon = now - timedelta(days=now.weekday())
mon_str = mon.strftime('%Y-%m-%d')
week_days = {(mon + timedelta(days=i)).day for i in range(7)}

with open('data/crm-data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

matching = [
    f"{p['domain']} (CR: {p['cr']})"
    for p in data.get('projects', [])
    if p.get('lifecycle') == 'Active' and int(p.get('cr', 0)) in week_days
]

task_text = (
    f"Send Content Requests (Mon-Sun CRs): {', '.join(matching)}"
    if matching else "Send Content Requests (Mon-Sun CRs): No CR dates this week"
)

already_exists = any(
    t.get('date') == mon_str and 'content request' in t.get('task', '').lower()
    for t in data.get('calendarTasks', [])
)

if not already_exists:
    data.setdefault('calendarTasks', []).append({
        "id": f"cr_auto_{mon_str}",
        "date": mon_str,
        "day": "Mon",
        "task": task_text,
        "project": "All projects",
        "pm": "-",
        "executive": "-",
        "status": "Pending"
    })
    with open('data/crm-data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print(f"Added Monday CR task for {mon_str}: {task_text}")
else:
    print(f"Monday CR task for {mon_str} already exists.")
