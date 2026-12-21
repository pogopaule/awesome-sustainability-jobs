import re
from itertools import groupby

import yaml
from jinja2 import Template

from utils import DATA_FILE, ROOT_DIR, SRC_DIR, denormalize, map_reduce


def nest(seq, keys):
    if not keys:
        return seq

    first_key, *rest_keys = keys

    def keyfunc(x):
        return x[first_key]

    grouped = groupby(sorted(seq, key=keyfunc), key=keyfunc)
    result = {}
    for key, value in grouped:
        result[key] = nest(list(value), rest_keys)

    return result


def toc_link(link):
    return "#" + re.sub(r"[^a-zA-Z-]", "", link.lower().replace(" ", "-"))


def composed(f, g):
    return lambda x: f(g(x))


def unique_by_country(l):
    return {k["country"]: k for k in l}.values()


def remove_duplicate_country_entry(job):
    job["geo"] = unique_by_country(job["geo"])
    return job


with open(DATA_FILE) as stream:
    try:
        DATA = yaml.safe_load(stream)

        DENORMALIZED_JOBS = map_reduce(
            composed(denormalize, remove_duplicate_country_entry), DATA["jobs"]
        )

        NESTED_JOBS = nest(DENORMALIZED_JOBS, ["country", "field"])
        FIELDS = NESTED_JOBS.keys()
        NESTED_JOBPORTALS = nest(DATA["jobportals"], ["country"])

        TEMPLATE = Template((SRC_DIR / "template.md").read_text())

        README = TEMPLATE.render(
            jobs=NESTED_JOBS, jobportals=NESTED_JOBPORTALS, toc_link=toc_link
        )

        with open(ROOT_DIR / "README.md", "w") as readme_file:
            readme_file.write(README)

    except yaml.YAMLError as error:
        print(error)
