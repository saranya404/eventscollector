import requests

API_URL = "http://127.0.0.1:5000/api/events"

def collect_events():
    sample_events = [
        {
            "name": "Weekly Coding Contest",
            "category": "Competition",
            "datetime": "2025-12-30 18:00",
            "platform": "CodeArena",
            "link": "https://example.com",
            "mode": "Online",
            "source": "AutoJob"
        }
    ]

    for event in sample_events:
        try:
            res = requests.post(API_URL, json=event)
            print("Event sync:", res.status_code)
        except Exception as e:
            print("Error posting event:", e)
