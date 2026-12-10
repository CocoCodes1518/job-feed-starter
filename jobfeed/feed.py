"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)


def _squash(text):
    """Trim and collapse inner whitespace ('  New   Delhi ' -> 'New Delhi')."""
    return " ".join(str(text).split())


def normalize_city(city):
    """Canonical city name. Aliases match in any letter case; others are Title Cased."""
    c = _squash(city)
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # '0-2 yrs' -> 0, '1-3 years' -> 1, '5+ years' -> 5: the FIRST number is the minimum.
    return int(nums[0]) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def _dedupe_key(job):
    # Case-insensitive, and the city is normalised so 'Gurgaon' == 'Gurugram'.
    # The url is deliberately NOT part of the key, so ?utm_source=... can't create a "new" post.
    return (
        _squash(job["company"]).casefold(),
        _squash(job["title"]).casefold(),
        normalize_city(job["city"]).casefold(),
    )


def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city). First one wins."""
    seen, out = set(), []
    for j in jobs:
        k = _dedupe_key(j)
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]
