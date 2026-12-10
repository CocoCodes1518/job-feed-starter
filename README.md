# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

## Frontend (fresher feed page)
- Rebuild the feed data: `python scripts/build_feed.py` (writes `docs/feed.js`)
- Preview locally: just open `docs/index.html` in a browser
- Deploy: GitHub Pages, branch `main`, folder `/docs`
