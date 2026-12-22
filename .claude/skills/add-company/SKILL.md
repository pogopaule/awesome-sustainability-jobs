---
name: add-company
description: Research a company from its URL and add it as a new entry to src/data.yaml.
disable-model-invocation: true
argument-hint: <company url>
---

Turn the URL in the arguments into a new, verified entry in `src/data.yaml`. Every value you write comes from a page you fetched or a search result you saw; a value you cannot source stays empty or `false` and goes on the open questions list.

## 1. Gate

- Search `src/data.yaml` for the domain and the company name. A hit means a duplicate: stop and report the existing entry.
- Fetch the website. Follow redirects and use the final URL. A company that was bought or renamed follows the rule in `AGENTS.md`.
- Decide fit: the company's core business has to reduce environmental harm. A big company with a green side project is greenwashing for this list. When it fails, stop and say why.
- A job board, not a company, belongs to `/add-jobboard`: stop and say so.

Done when the company is new, still exists, and fits.

## 2. Research

Fill every field of the template comment at the top of `src/data.yaml`. Sources: the home page, about, careers and imprint/contact pages, the job board the careers page links to (Greenhouse, Lever, Personio, Workable, ...), and web search.

- `website`: the home page root, https, trailing slash.
- `description`: what the company does in one short, plain English phrase. Read a few existing entries and match their tone.
- `field`: one of `FIELDS` in `src/test_data.py`. Pick the closest; when none fits, ask the user whether to add a new field.
- `remote`: `true` when any open role or the careers page offers remote work.
- `speculative`: `true` when the careers page invites open or speculative applications.
- `geo`: one location per office with open roles, at city level. `country` spelled like the keys of `COUNTRY_BOXES` in `src/test_data.py`; a new country also gets a box there. A fully remote company uses `country: Remote` near the other Remote entries' coordinates, shifted slightly so the map markers don't overlap.
- `review`: the company's Glassdoor reviews page, or kununu for German-speaking companies. Only a URL you found that belongs to this exact company.

Done when every field holds a sourced value or sits on the open questions list.

## 3. Write

- Insert the entry as text directly below the template comment in `src/data.yaml`, indented like its neighbours. Never round-trip the file through a YAML library.
- Run `just validate` until green, then `just generate`.
- Leave committing to the user.

## 4. Report

Show the entry, each value with the URL it came from, and the open questions list.
