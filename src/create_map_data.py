import json

import yaml

from utils import DATA_FILE, ROOT_DIR, denormalize, map_reduce

with open(DATA_FILE) as stream:
    try:
        data = yaml.safe_load(stream)

        companies = map_reduce(denormalize, data["jobs"])

        with open(ROOT_DIR / "map" / "map-data.js", "w") as map_data:
            map_data.write("locations = [\n")

            for company in companies:
                if company["geo"]["lat"]:
                    company_json = json.dumps(company)
                    map_data.write(f"  {company_json},\n")

            map_data.write("]\n")

    except yaml.YAMLError as error:
        print(error)
