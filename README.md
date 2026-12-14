# Storm Guardian

A Python program that watches live National Weather Service alerts for Arlington, Texas, and prints each new one once.

## Why

North Texas gets tornadoes, floods and ice storms. My goal is to build a helper that puts official alerts into plain language, so people notice them and know what to do.

## What it does now

- Checks for active alerts every 60 seconds
- Shows the event, severity, urgency, headline and instructions
- Shows each alert only once
- Keeps running if the network fails, and says that it could not check

## Run it

You need Python 3. There is nothing else to install.

```
python storm.py       # alerts for Arlington
python storm.py TX    # alerts for all of Texas
```

Press Ctrl+C to stop. To watch another place, change `LAT` and `LON` in `storm.py`.

## How it works

1. `build_url` picks a location or a whole state
2. `fetch_alerts` requests the data from the National Weather Service API
3. `format_alert` turns one alert into readable text
4. `main` repeats this and remembers alert ids in a set

## Planned

- Speak alerts out loud with Piper (text to speech)
- Explain alerts in simple language with a local AI model
- Send alerts to family members' phones
- Replay past storms to measure missed alerts and delay

## Limitations

- Only prints to the terminal
- Forgets which alerts it has seen when restarted
- Not a replacement for official emergency warnings

## Author

Sulav Niroula
