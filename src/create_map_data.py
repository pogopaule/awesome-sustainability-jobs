import json

from utils import ROOT_DIR, denormalize, load_data


def main():
    data = load_data()

    lines = ["locations = ["]
    for job in data["jobs"]:
        for company in denormalize(job):
            if company["geo"]["lat"]:
                lines.append(f"  {json.dumps(company)},")
    lines.append("]")

    (ROOT_DIR / "map" / "map-data.js").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
