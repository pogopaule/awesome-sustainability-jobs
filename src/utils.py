from functools import reduce
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent
DATA_FILE = SRC_DIR / "data.yaml"


def map_reduce(map_function, lst):
    """
    Implementation of map-reduce where the reduce is /a b -> a+b
    :param map_function: the function that is applied on every element of list before reduction
    :param lst: the non-empty list to be map-reduced
    :return: map-reduced list
    """
    if not lst:
        raise ValueError("lst can not be empty")
    return reduce(lambda a, b: a + b, map(map_function, lst))


def denormalize(job):
    """
    Denormalize a job entry by geo field.
    So if a job has three geo entries, this function returns a list of three job entries with one geo entry each.
    :param job: a job as found in data.yaml
    :return: job in a denormalized form
    """
    result = []
    for location in job["geo"]:
        job_copy = job.copy()
        del job_copy["geo"]
        job_copy["country"] = location["country"]
        job_copy["geo"] = {"lat": location["lat"], "long": location["long"]}
        result.append(job_copy)

    return result
