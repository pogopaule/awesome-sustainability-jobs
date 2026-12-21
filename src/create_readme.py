import re

from jinja2 import Template

from utils import ROOT_DIR, SRC_DIR, denormalize, load_data


def toc_link(link):
    return "#" + re.sub(r"[^a-zA-Z-]", "", link.lower().replace(" ", "-"))


def one_location_per_country(job):
    # The README lists a company once per country, even if it has several offices there.
    unique_geo = {location["country"]: location for location in job["geo"]}
    return {**job, "geo": list(unique_geo.values())}


def main():
    data = load_data()

    jobs = [
        entry
        for job in data["jobs"]
        for entry in denormalize(one_location_per_country(job))
    ]

    template = Template((SRC_DIR / "template.md").read_text())
    readme = template.render(
        jobs=jobs, jobportals=data["jobportals"], toc_link=toc_link
    )

    (ROOT_DIR / "README.md").write_text(readme)


if __name__ == "__main__":
    main()
