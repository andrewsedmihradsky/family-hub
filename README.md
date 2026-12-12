# Family hub

A wall-tablet dashboard shown in Fully Kiosk. `index.html` is the page; `data.json` holds this week's meals, shopping list and upcoming games, and is updated each week by a scheduled task in Claude.

`news.json` holds CBC News' top five stories. The **Update CBC news** GitHub Actions job (`.github/workflows/news.yml`) refreshes it about every 30 minutes using `scripts/fetch_news.py`.
