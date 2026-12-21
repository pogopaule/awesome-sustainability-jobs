from pathlib import Path

import yaml

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent
DATA_FILE = SRC_DIR / "data.yaml"


def load_data():
    with open(DATA_FILE) as stream:
        return yaml.safe_load(stream)


def denormalize(job):
    """
    Split a job with several geo entries into one job per geo entry.
    :param job: a job as found in data.yaml
    :return: list of jobs, each with a single geo entry and its country
    """
    result = []
    for location in job["geo"]:
        job_copy = job.copy()
        # Re-inserting geo after country keeps the key order of map-data.js stable.
        del job_copy["geo"]
        job_copy["country"] = location["country"]
        job_copy["geo"] = {"lat": location["lat"], "long": location["long"]}
        result.append(job_copy)

    return result
