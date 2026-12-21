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
[working-directory('src')]
readme:
    uv run create_readme.py

# Regenerate map/map-data.js from src/data.yaml
[working-directory('src')]
map:
    uv run create_map_data.py

# Scrape company ratings into src/data.yaml (opens Chrome)
[working-directory('src')]
reviews:
    uv run update_reviews.py
