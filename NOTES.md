# NOTES (frontend track)
1. **What broke:** `min_years` took the LAST number, so "0-2 yrs" -> 2 and "1-3 years" -> 3 and those freshers vanished; aliases like "Bangalore" missed because the lookup was case-sensitive (only "bangalore" matched).
2. **What broke:** `dedupe` compared raw company/title/city, so "Data Analyst"/"DATA ANALYST" and "Pune"/"pune" were counted twice (325 posts -> 231 unique).
3. **What I changed:** `min_years` uses the FIRST number; `normalize_city` lowercases for alias lookup; `dedupe` key is case-insensitive, whitespace-trimmed and uses the normalised city. The url is not in the key, so `?utm_source` cannot make a duplicate. Function names and tests untouched.
4. **What I built:** `scripts/build_feed.py` writes `docs/feed.js` (164 fresher posts) using the same Python code; `docs/index.html` is one mobile-first page (city filter, search by role/company, newest first, empty state).
5. **Threw away:** a framework/bundler for the page (not worth it for one screen), and a Python-vs-JS copy of the cleaning rules; the page only reads the built feed.js.
6. **Not done:** backend track (no `search()` or `/jobs` endpoint). No automated test for the page, only a manual jsdom check of filter + search.
7. **Known data oddity left as is:** some "Senior" titles are tagged 0-1 years; I trust the experience field, not the title.
8. **Re-run:** `pip install pytest && pytest -q`, `python scripts/build_feed.py`, open `docs/index.html`.
