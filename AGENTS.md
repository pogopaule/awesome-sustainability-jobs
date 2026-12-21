# AGENTS.md

A curated list of sustainability companies. `src/data.yaml` is the source of truth; `README.md` and `map/map-data.js` are generated from it. Commands live in the `justfile`.

## Editing data

- Change `src/data.yaml` (content) or `src/template.md` (structure), then run `just validate` and `just generate` and commit the generated files with it. There is no CI; generation happens locally.
- Edit `data.yaml` as text, line by line. Loading and re-dumping it with a YAML library reformats the whole file.
- An entry links to the company `website` and, optionally, a `review` page (kununu or Glassdoor). Job page links were dropped on purpose: they break too often.
- A `description` is one short English phrase saying what the company does, without marketing language.
- Companies that were bought or renamed: rename the entry when the new company still fits the list's mission; remove it when it was absorbed by a large company outside the sustainability field or has shut down.

## Checking links

- `just check-links` runs lychee. 403 and 429 count as OK, because many sites block bots with them.
- lychee reports a dead domain that was taken over and now redirects to spam as OK. `just check-domains` catches those, and websites that moved to another domain.

## Changing the generator

- Refactors of `src/generate.py` or `src/template.md` must produce byte-identical output: after `just generate`, `git diff README.md map/map-data.js` is empty.
