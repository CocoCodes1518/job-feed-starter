"""Build docs/feed.js from data/jobs.json using the SAME Python cleaning code the tests cover.

Run from the repo root:  python scripts/build_feed.py
"""
import json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from jobfeed.feed import load, fresher_feed  # noqa: E402

feed = fresher_feed(load("data/jobs.json"))
feed.sort(key=lambda j: (j["posted_on"], j["id"]), reverse=True)  # newest first

# A <script> file (not fetch of a .json) so the page also works when index.html is double-clicked.
with open("docs/feed.js", "w") as f:
    f.write("window.FEED = " + json.dumps(feed, indent=1) + ";\n")

print(f"wrote docs/feed.js with {len(feed)} fresher jobs")
