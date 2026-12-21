import re
from itertools import groupby

from jinja2 import Template

from utils import ROOT_DIR, SRC_DIR, denormalize, load_data


def nest(seq, keys):
    if not keys:
        return seq

    first_key, *rest_keys = keys

    def keyfunc(x):
        return x[first_key]

    grouped = groupby(sorted(seq, key=keyfunc), key=keyfunc)
    return {key: nest(list(value), rest_keys) for key, value in grouped}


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
        jobs=nest(jobs, ["country", "field"]),
        jobportals=nest(data["jobportals"], ["country"]),
        toc_link=toc_link,
    )

    (ROOT_DIR / "README.md").write_text(readme)


if __name__ == "__main__":
    main()
