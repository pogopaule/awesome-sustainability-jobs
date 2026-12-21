import random
import time

import oyaml as yaml
import requests
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

from utils import DATA_FILE

# https://github.com/yaml/pyyaml/issues/234#issuecomment-765894586


class Dumper(yaml.Dumper):
    def increase_indent(self, flow=False, *args, **kwargs):
        return super().increase_indent(flow=flow, indentless=False)


# https://stackoverflow.com/questions/37200150/can-i-dump-blank-instead-of-null-in-yaml-pyyaml
def represent_none(self, _):
    return self.represent_scalar("tag:yaml.org,2002:null", "")


def dump_data(data):
    with open(DATA_FILE, "w") as file:
        yaml.dump(data, file, allow_unicode=True, width=10000, Dumper=Dumper)


chrome_options = Options()
# chrome_options.add_argument("--headless")
driver = webdriver.Chrome(options=chrome_options)

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:85.0) Gecko/20100101 Firefox/85.0"
}
yaml.add_representer(type(None), represent_none)

with open(DATA_FILE) as stream:
    try:
        data = yaml.safe_load(stream)

        jobs = data["jobs"]

        for index, job in enumerate(jobs):
            url = job["review"]
            if url:
                print(url + ": ", end="", flush=True)

                if url.startswith("https://www.kununu"):
                    response = requests.get(url, headers=headers)
                    content = response.text
                    index = content.find('<span class="index__value__')
                    try:
                        offset = 56
                        rating = float(
                            content[index + offset : index + offset + 3].replace(
                                ",", "."
                            )
                        )
                        print(rating)
                        job["rating"] = rating
                    except ValueError as error:
                        print(error)

                if url.startswith("https://www.glassdoor"):
                    try:
                        driver.get(url)
                        rating = driver.find_element(
                            By.CLASS_NAME,
                            "rating-headline-average__rating-headline-average-module__rating",
                        ).text
                        print(rating)
                        job["rating"] = rating
                    except (NoSuchElementException, TimeoutException) as e:
                        print("error getting rating", e)

                time.sleep(random.randint(15, 20))
                dump_data(data)

    except yaml.YAMLError as error:
        print(error)
