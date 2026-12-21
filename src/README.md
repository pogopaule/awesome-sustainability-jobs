To develop locally you need [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/).

```sh
just            # list available recipes
just test       # run tests
just lint       # lint and format Python code
just generate   # regenerate README.md and map/map-data.js from data.yaml
just reviews    # scrape ratings into data.yaml (opens Chrome)
```

## Maintainers

`README.md` and `map/map-data.js` are generated from `data.yaml` and are not
updated automatically. After merging contributions:

```sh
git pull
just test
just generate
git commit -am "Regenerate README and map"
git push
```
