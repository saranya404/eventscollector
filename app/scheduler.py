from apscheduler.schedulers.background import BackgroundScheduler
from scraper.scrape_events import collect_events

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.add_job(
        collect_events,
        trigger="interval",
        hours=6
    )
    scheduler.start()
