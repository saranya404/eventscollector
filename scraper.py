import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json

# Replace with your POST API endpoint
POST_URL = "http://127.0.0.1:5000/api/events"

def scrape_events():
    url = "https://example-events.com/upcoming"
    headers = {"User-Agent": "EventCollectorBot/1.0"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch page")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    events_list = []

    # Example: site has <div class="event-item">
    for div in soup.find_all("div", class_="event-item"):
        name = div.find("h2").text.strip()
        category = div.find("span", class_="category").text.strip()
        datetime_str = div.find("span", class_="datetime").text.strip()
        platform = div.find("span", class_="platform").text.strip()
        link = div.find("a", class_="register")["href"]
        mode = div.find("span", class_="mode").text.strip()

        event = {
            "name": name,
            "category": category,
            "datetime": datetime_str,
            "platform": platform,
            "link": link,
            "mode": mode,
            "source": "Scraper"
        }

        events_list.append(event)

    # Send to backend POST API
    for event in events_list:
        res = requests.post(POST_URL, json=event)
        if res.status_code == 201:
            print(f"Added: {event['name']}")
        elif res.status_code == 409:
            print(f"Duplicate skipped: {event['name']}")
        else:
            print(f"Error adding event: {event['name']}", res.text)

if __name__ == "__main__":
    scrape_events()
