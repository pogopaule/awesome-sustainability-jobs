# Contribution Guidelines

## What can I contribute?

- Fix a broken link
- Add one or more links to companies or job portals
- Suggest structural changes
- Spread the word 📣

## How can I contribute?

The easiest way: [suggest a company or job board](https://github.com/pogopaule/awesome-sustainability-jobs/issues/new?template=suggest-company.yml) and a maintainer adds it.

To add it yourself:

1. Change or add content.
    - Only add companies that genuinely work on sustainability, not ones that greenwash.
    - [data.yaml](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/src/data.yaml) is the place where you change **content**.
    - [template.md](https://github.com/pogopaule/awesome-sustainability-jobs/blob/main/src/template.md) is the place where you change **structure**.
2. Run `just validate` to check your changes (see [Development](#development)).
3. Open a pull request.

## Development

To develop locally you need [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).
Checking links also needs [lychee](https://lychee.cli.rs/).

```sh
just              # list available recipes
just test         # run tests
just validate     # check src/data.yaml
just lint         # lint and format Python code
just generate     # regenerate README.md and map/map-data.js from src/data.yaml
just check-links  # report broken links in README.md
just check-domains  # report websites that moved to another domain or show spam
```

## Maintainers

`README.md` and `map/map-data.js` are generated from `src/data.yaml` and are not
updated automatically. After merging contributions:

```sh
git pull
just test
just generate
git commit -am "Regenerate README and map"
git push
```

GitHub Pages serves the repository root of `main`, so the push also updates the
[map](https://pogopaule.github.io/awesome-sustainability-jobs/map/).
