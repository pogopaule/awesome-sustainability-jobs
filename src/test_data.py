"""Checks for src/data.yaml. Run with `just validate`."""

from collections import Counter
from urllib.parse import urlparse

import pytest
import yaml

from generate import SRC_DIR

DATA = yaml.safe_load((SRC_DIR / "data.yaml").read_text())
COMPANIES = DATA["companies"]
PORTALS = DATA["jobportals"]

FIELDS = {
    "Carbon Analysis, Capture and Offsetting",
    "Circular Economy",
    "Electric Mobility",
    "Energy Efficiency",
    "Food and Agriculture",
    "Misc.",
    "Renewable Energies",
    "Sharing Economy",
    "Social Impact",
    "Sustainable Consumption",
    "Sustainable Finance",
    "Sustainable Mobility",
}
REVIEW_HOSTS = {"www.kununu.com", "www.glassdoor.com", "www.glassdoor.co.uk"}

# Rough bounding boxes (lat_min, lat_max, long_min, long_max). They only catch
# coordinates that are clearly in the wrong country, e.g. a "USA" office in England.
# Add a box here when a company is listed in a new country.
COUNTRY_BOXES = {
    "Australia": (-44, -10, 112, 154),
    "Austria": (46.3, 49.1, 9.5, 17.2),
    "Brazil": (-34, 5.5, -74, -34),
    "Canada": (41.6, 83.2, -141, -52.6),
    "Czech Republic": (48.5, 51.1, 12.0, 18.9),
    "Denmark": (54.5, 57.8, 8.0, 15.2),
    "Estonia": (57.5, 59.7, 21.7, 28.3),
    "France": (41.3, 51.1, -5.2, 9.6),
    "Germany": (47.2, 55.1, 5.8, 15.1),
    "Greece": (34.8, 41.8, 19.3, 29.7),
    "India": (6.5, 35.5, 68, 97.5),
    "Ireland": (51.4, 55.4, -10.5, -5.9),
    "Israel": (29.4, 33.4, 34.2, 35.9),
    "Italy": (35.4, 47.1, 6.6, 18.6),
    "Luxembourg": (49.4, 50.2, 5.7, 6.6),
    "Malta": (35.8, 36.1, 14.1, 14.6),
    "Netherlands": (50.7, 53.6, 3.3, 7.3),
    "Norway": (57.9, 71.2, 4.5, 31.1),
    "Portugal": (36.9, 42.2, -9.6, -6.1),
    "Romania": (43.6, 48.3, 20.2, 29.7),
    "Rwanda": (-2.9, -1.0, 28.8, 30.9),
    "Spain": (27.6, 43.8, -18.2, 4.4),
    "Sweden": (55.3, 69.1, 11.0, 24.2),
    "Switzerland": (45.8, 47.8, 5.9, 10.5),
    "Taiwan": (21.9, 25.3, 119.3, 122.0),
    "UK": (49.9, 60.9, -8.7, 1.8),
    "USA": (18.9, 71.4, -179.2, -66.9),
}
MARGIN = 0.5
# Fully remote companies share a placeholder spot in the Atlantic, so the map can show them.
REMOTE = "Remote"
PORTAL_COUNTRIES = set(COUNTRY_BOXES) | {"Worldwide"}


def by_name(entries):
    return pytest.mark.parametrize("entry", entries, ids=[e["name"] for e in entries])


@by_name(COMPANIES)
def test_company(entry):
    assert list(entry) == [
        "name",
        "website",
        "description",
        "remote",
        "speculative",
        "field",
        "geo",
        "review",
    ], "keys in this order, like the template at the top of data.yaml"
    assert entry["website"].startswith("https://")
    assert isinstance(entry["remote"], bool)
    assert isinstance(entry["speculative"], bool)
    assert entry["field"] in FIELDS, f"unknown field, use one of {sorted(FIELDS)}"
    assert entry["geo"], "at least one location"
    if entry["review"]:
        assert urlparse(entry["review"]).hostname in REVIEW_HOSTS


@by_name(COMPANIES)
def test_description(entry):
    description = entry["description"]
    assert description[0].isupper(), "start with a capital letter"
    assert not description.endswith("."), "one short phrase, no full stop"
    assert len(description) <= 100, "keep it to one short phrase"


@by_name(COMPANIES)
def test_locations(entry):
    for location in entry["geo"]:
        assert list(location) == ["country", "lat", "long"]
        country = location["country"]
        if country == REMOTE:
            continue
        # Without coordinates the company is listed in the README but left off the map.
        if location["lat"] is None and location["long"] is None:
            continue
        assert country in COUNTRY_BOXES, (
            f"unknown country {country!r}, add it to COUNTRY_BOXES"
        )
        lat_min, lat_max, long_min, long_max = COUNTRY_BOXES[country]
        assert lat_min - MARGIN <= location["lat"] <= lat_max + MARGIN, (
            f"{location} is not in {country}"
        )
        assert long_min - MARGIN <= location["long"] <= long_max + MARGIN, (
            f"{location} is not in {country}"
        )


@by_name(PORTALS)
def test_portal(entry):
    assert list(entry) == ["name", "website", "country"]
    assert entry["website"].startswith("https://")
    assert entry["country"] in PORTAL_COUNTRIES


@pytest.mark.parametrize("entries", [COMPANIES, PORTALS], ids=["companies", "portals"])
def test_no_duplicate_websites(entries):
    hosts = Counter(
        (
            urlparse(e["website"]).hostname.removeprefix("www."),
            urlparse(e["website"]).path.rstrip("/"),
        )
        for e in entries
    )
    assert [h for h, n in hosts.items() if n > 1] == []


def test_no_duplicate_company_names():
    names = Counter(c["name"].casefold() for c in COMPANIES)
    assert [n for n, count in names.items() if count > 1] == []
