import json, os, uuid, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo

now = datetime.now(ZoneInfo("Africa/Cairo"))
url = f"https://api.aladhan.com/v1/timingsByCity/{now:%d-%m-%Y}?city=Cairo&country=Egypt&method=5&iso8601=true"
times = json.load(urllib.request.urlopen(url))["data"]["timings"]
names = {"Fajr": "الفجر", "Dhuhr": "الظهر", "Asr": "العصر", "Maghrib": "المغرب", "Isha": "العشاء"}

for key, name in names.items():
    when = datetime.fromisoformat(times[key])
    if when <= now:
        continue
    text = f"حان وقت صلاة {name} 🤍"
    body = {
        "app_id": os.environ["APP_ID"],
        "target_channel": "push",
        "included_segments": ["Total Subscriptions"],
        "headings": {"en": "صحبة الصلاة"},
        "contents": {"en": text},
        "send_after": when.isoformat(),
        "idempotency_key": str(uuid.uuid5(uuid.NAMESPACE_URL, when.isoformat())),
    }
    req = urllib.request.Request(
        "https://api.onesignal.com/notifications",
        json.dumps(body).encode(),
        {"Authorization": "Key " + os.environ["API_KEY"], "Content-Type": "application/json"},
    )
    print(name, urllib.request.urlopen(req).read().decode())
