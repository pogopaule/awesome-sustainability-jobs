default:
    @just --list

# Run the test suite
test *args:
    uv run --locked pytest {{ args }}

# Lint and format Python code
lint:
    uv run ruff check --fix
    uv run ruff format

# Regenerate README.md and map/map-data.js from src/data.yaml
generate: readme map

# Regenerate README.md from src/data.yaml
readme:
    uv run src/create_readme.py

# Regenerate map/map-data.js from src/data.yaml
map:
    uv run src/create_map_data.py

# Scrape company ratings into src/data.yaml (opens Chrome)
reviews:
    uv run src/update_reviews.py
