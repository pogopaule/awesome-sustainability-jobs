default:
    @just --list

# Run the test suite
test *args:
    uv run --locked pytest {{ args }}

# Check src/data.yaml for missing fields, duplicates and misplaced coordinates
validate:
    uv run --locked pytest src/test_data.py -q

# Lint and format Python code
lint:
    uv run ruff check --fix
    uv run ruff format

# Regenerate README.md and map/map-data.js from src/data.yaml
generate:
    uv run src/generate.py

# Check README and contribution docs for broken links (needs lychee)
check-links: generate
    lychee README.md CONTRIBUTING.md

# Find websites that now redirect to another domain or show spam or parked pages
check-domains:
    uv run src/check_domains.py
