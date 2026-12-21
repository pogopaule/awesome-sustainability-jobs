import random
import time

import requests
import yaml
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By

from utils import DATA_FILE, load_data

KUNUNU_HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:85.0) Gecko/20100101 Firefox/85.0"
}
KUNUNU_RATING_MARKER = '<span class="index__value__'
KUNUNU_RATING_OFFSET = 56
GLASSDOOR_RATING_CLASS = (
    "rating-headline-average__rating-headline-average-module__rating"
)


# https://github.com/yaml/pyyaml/issues/234#issuecomment-765894586
class Dumper(yaml.SafeDumper):
    def increase_indent(self, flow=False, *args, **kwargs):
        return super().increase_indent(flow=flow, indentless=False)


# https://stackoverflow.com/questions/37200150/can-i-dump-blank-instead-of-null-in-yaml-pyyaml
def represent_none(self, _):
    return self.represent_scalar("tag:yaml.org,2002:null", "")


Dumper.add_representer(type(None), represent_none)


def dump_data(data):
    with open(DATA_FILE, "w") as file:
        yaml.dump(
            data,
            file,
            allow_unicode=True,
            width=10000,
            Dumper=Dumper,
            sort_keys=False,
        )


def kununu_rating(url):
    content = requests.get(url, headers=KUNUNU_HEADERS).text
    start = content.find(KUNUNU_RATING_MARKER) + KUNUNU_RATING_OFFSET
    try:
        return float(content[start : start + 3].replace(",", "."))
    except ValueError as error:
        print(error)
        return None


def glassdoor_rating(driver, url):
    try:
        driver.get(url)
        return float(driver.find_element(By.CLASS_NAME, GLASSDOOR_RATING_CLASS).text)
    except (NoSuchElementException, TimeoutException, ValueError) as error:
        print("error getting rating", error)
        return None


def main():
    data = load_data()
    driver = webdriver.Chrome()
    try:
        for job in data["jobs"]:
            url = job["review"]
            if not url:
                continue

            print(url + ": ", end="", flush=True)
            if url.startswith("https://www.kununu"):
                rating = kununu_rating(url)
            elif url.startswith("https://www.glassdoor"):
                rating = glassdoor_rating(driver, url)
            else:
                rating = None

            if rating is not None:
                print(rating)
                job["rating"] = rating

            # Save after every company so an aborted run keeps its progress.
            dump_data(data)
            # Throttle requests to avoid being blocked by the review sites.
            time.sleep(random.randint(15, 20))
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
