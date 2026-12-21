"""Generate README.md and map/map-data.js from data.yaml."""

import json
import re
from pathlib import Path

import yaml
from jinja2 import Template

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent


def denormalize(job):
    """Split a job with several geo entries into one job per geo entry."""
    result = []
    for location in job["geo"]:
        job_copy = job.copy()
        # Re-inserting geo after country keeps the key order of map-data.js stable.
        del job_copy["geo"]
        job_copy["country"] = location["country"]
        job_copy["geo"] = {"lat": location["lat"], "long": location["long"]}
        result.append(job_copy)

    return result


def one_location_per_country(job):
    # The README lists a company once per country, even if it has several offices there.
    unique_geo = {location["country"]: location for location in job["geo"]}
    return {**job, "geo": list(unique_geo.values())}


def toc_link(link):
    return "#" + re.sub(r"[^a-zA-Z-]", "", link.lower().replace(" ", "-"))


def render_readme(data):
    jobs = [
        entry
        for job in data["jobs"]
        for entry in denormalize(one_location_per_country(job))
    ]
    template = Template((SRC_DIR / "template.md").read_text())
    return template.render(jobs=jobs, jobportals=data["jobportals"], toc_link=toc_link)


def render_map_data(data):
    lines = ["locations = ["]
    for job in data["jobs"]:
        for company in denormalize(job):
            if company["geo"]["lat"]:
                lines.append(f"  {json.dumps(company)},")
    lines.append("]")
    return "\n".join(lines) + "\n"


def main():
    data = yaml.safe_load((SRC_DIR / "data.yaml").read_text())
    (ROOT_DIR / "README.md").write_text(render_readme(data))
    (ROOT_DIR / "map" / "map-data.js").write_text(render_map_data(data))


if __name__ == "__main__":
    main()
