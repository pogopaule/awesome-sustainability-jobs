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
generate:
    uv run src/generate.py
