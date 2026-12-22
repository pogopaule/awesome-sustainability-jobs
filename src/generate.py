"""Generate README.md and map/map-data.js from data.yaml."""

import json
import re
from pathlib import Path

import yaml
from jinja2 import Template

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent


def denormalize(company):
    """Split a company with several geo entries into one entry per geo entry."""
    result = []
    for location in company["geo"]:
        entry = company.copy()
        # Re-inserting geo after country keeps the key order of map-data.js stable.
        del entry["geo"]
        entry["country"] = location["country"]
        entry["geo"] = {"lat": location["lat"], "long": location["long"]}
        result.append(entry)

    return result


def one_location_per_country(company):
    # The README lists a company once per country, even if it has several offices there.
    unique_geo = {location["country"]: location for location in company["geo"]}
    return {**company, "geo": list(unique_geo.values())}


def toc_link(link):
    return "#" + re.sub(r"[^a-zA-Z-]", "", link.lower().replace(" ", "-"))


def render_readme(data):
    companies = [
        entry
        for company in data["companies"]
        for entry in denormalize(one_location_per_country(company))
    ]
    template = Template((SRC_DIR / "template.md").read_text())
    return template.render(
        companies=companies, jobportals=data["jobportals"], toc_link=toc_link
    )


def render_map_data(data):
    lines = ["locations = ["]
    for company in data["companies"]:
        for entry in denormalize(company):
            if entry["geo"]["lat"]:
                lines.append(f"  {json.dumps(entry)},")
    lines.append("]")
    return "\n".join(lines) + "\n"


def main():
    data = yaml.safe_load((SRC_DIR / "data.yaml").read_text())
    (ROOT_DIR / "README.md").write_text(render_readme(data))
    (ROOT_DIR / "map" / "map-data.js").write_text(render_map_data(data))


if __name__ == "__main__":
    main()
