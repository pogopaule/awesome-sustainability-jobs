---
name: add-jobboard
description: Research a job board from its URL and add it as a new entry to the jobportals list in src/data.yaml.
disable-model-invocation: true
argument-hint: <job board url>
---

Turn the URL in the arguments into a new, verified entry in the `jobportals` list of `src/data.yaml`. Every value you write comes from a page you fetched or a search result you saw; a value you cannot source goes on the open questions list.

## 1. Gate

- Search `src/data.yaml` for the domain and the board's name. A hit means a duplicate: stop and report the existing entry.
- Fetch the website. Follow redirects and use the final URL.
- Decide fit: the board, or a recruiter specialised in the field, lists mainly sustainability jobs. A general job board with a green filter fails. When it fails, stop and say why.
- A company, not a job board, belongs to `/add-company`: stop and say so.

Done when the board is new, live, and fits.

## 2. Research

- `name`: the board's own name, without a tagline.
- `website`: https, the page that lists the jobs (the root when it does), trailing slash on a root.
- `country`: the country most listed jobs are in, spelled like the keys of `COUNTRY_BOXES` in `src/test_data.py` (a new country also gets a box there); `Worldwide` when the jobs span several countries.

Done when all three fields hold a sourced value or sit on the open questions list.

## 3. Write

- Insert the entry as text directly below the `jobportals:` line in `src/data.yaml`, indented like its neighbours. Never round-trip the file through a YAML library.
- Run `just validate` until green, then `just generate`.
- Leave committing to the user.

## 4. Report

Show the entry, each value with the URL it came from, and the open questions list.
