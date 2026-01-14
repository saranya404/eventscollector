def __getattr__(name):
    if name == "collect_events":
        from scraper.scrape_events import collect_events
        return collect_events
    raise AttributeError(f"module '{__name__}' has no attribute '{name}'")

__all__ = ["collect_events"]
