"""Storm Guardian, step 1: print the weather alerts in effect right now."""

import json
import sys
import time
import urllib.request

# Center of Arlington, TX. Change this to the place you want to watch.
LAT, LON = 32.7357, -97.1081

# The weather service asks every app to say who it is.
USER_AGENT = "storm-guardian (github.com/YOUR_USERNAME)"

API = "https://api.weather.gov/alerts/active"


def build_url(state=None):
    """Alerts for a whole state if one is given, else for our point."""
    if state:
        return f"{API}?area={state.upper()}"
    return f"{API}?point={LAT},{LON}"


def fetch_alerts(url):
    """Ask the API for data and return a list of alerts (dictionaries)."""
    request = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": "application/geo+json"},
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        data = json.load(response)
    return [feature["properties"] for feature in data["features"]]


def format_alert(alert):
    """Turn one alert into readable text."""
    lines = [
        f"{alert['event']}  (severity: {alert['severity']}, urgency: {alert['urgency']})",
        alert.get("headline") or "",
        f"What to do: {alert.get('instruction') or 'No instructions given.'}",
    ]
    return "\n".join(line for line in lines if line)


def main():
    state = sys.argv[1] if len(sys.argv) > 1 else None
    seen = set()  # ids of alerts already printed
    print("Watching for alerts. Press Ctrl+C to stop.")
    while True:
        try:
            alerts = fetch_alerts(build_url(state))
            for alert in alerts:
                if alert["id"] not in seen:
                    print(format_alert(alert))
                    print("-" * 60)
                    seen.add(alert["id"])
            print("Checked at", time.strftime("%H:%M:%S"))
        except OSError as error:
            print(f"Could not reach the weather service: {error}")
        time.sleep(60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Stopped.")