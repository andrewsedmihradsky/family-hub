# Family hub

A wall-tablet dashboard shown in Fully Kiosk. `index.html` is the page; `data.json` holds this week's meals, shopping list and upcoming games, and is updated each week by a scheduled task in Claude.

`news.json` holds CBC News' top five stories. The **Update CBC news** GitHub Actions job (`.github/workflows/news.yml`) refreshes it about every 30 minutes using `scripts/fetch_news.py`.

`alerts.json` holds Environment Canada weather alerts for Hamilton (empty when none), refreshed by the same job using `scripts/fetch_alerts.py`.
The guest Wi-Fi name and password and the home address are typed into the hub's Settings on the tablet and saved only there, never in this repository.

`schedule.enc.json` is the family's TeamSnap schedule, locked with AES-256-GCM by `scripts/encrypt_schedule.py`. It's unreadable without the passcode, which is entered in the hub's Settings on the tablet and never stored here. A scheduled task in Claude refreshes it from Google Calendar.
