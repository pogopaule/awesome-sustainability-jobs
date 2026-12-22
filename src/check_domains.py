"""Flag websites that redirect to another domain or look like spam or parked pages.

lychee reports these as OK, because the page itself loads fine. Exit code 1 if anything is flagged.
"""

import html
import re
import ssl
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse

import yaml

DATA_FILE = Path(__file__).resolve().parent / "data.yaml"
USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
SPAM_TITLE = re.compile(
    r"casino|slot|togel|judi|poker|bet(?:ting)?\b|gacor|domain (?:is )?for sale|"
    r"buy this domain|parked|sedo|dan\.com|hugedomains|afternic|godaddy|this domain",
    re.IGNORECASE,
)
META_REFRESH = re.compile(
    r"http-equiv=[\"']refresh[\"'][^>]*url=['\"]?([^'\" >]+)", re.IGNORECASE
)
TITLE = re.compile(r"<title[^>]*>(.*?)</title>", re.DOTALL | re.IGNORECASE)
TWO_LEVEL_TLDS = {
    "co.uk",
    "com.au",
    "co.nz",
    "com.br",
    "co.jp",
    "co.za",
    "co.in",
    "com.sg",
}

# Certificate problems are lychee's job; skipping verification here still reveals where a dead domain now points.
SSL_CONTEXT = ssl.create_default_context()
SSL_CONTEXT.check_hostname = False
SSL_CONTEXT.verify_mode = ssl.CERT_NONE


def base_domain(url):
    parts = (urlparse(url).hostname or "").lower().split(".")
    n = 3 if ".".join(parts[-2:]) in TWO_LEVEL_TLDS else 2
    return ".".join(parts[-n:])


def fetch(url):
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "text/html"}
    )
    try:
        with urllib.request.urlopen(
            request, timeout=20, context=SSL_CONTEXT
        ) as response:
            return (
                response.status,
                response.geturl(),
                response.read(400_000).decode("utf-8", "replace"),
            )
    except urllib.error.HTTPError as error:
        return error.code, error.geturl() or url, ""
    except Exception as error:  # noqa: BLE001 - unreachable sites are lychee's job; report and move on
        return type(error).__name__, url, ""


def check(entry):
    url = entry["website"]
    status, final_url, body = fetch(url)
    if refresh := META_REFRESH.search(body):
        final_url = urljoin(final_url, refresh.group(1))
    match = TITLE.search(body)
    title = (
        re.sub(r"\s+", " ", html.unescape(match.group(1))).strip()[:80] if match else ""
    )
    flags = []
    if base_domain(final_url) != base_domain(url):
        flags.append("MOVED")
    if SPAM_TITLE.search(title):
        flags.append("SPAM?")
    return entry["name"], url, status, final_url, title, flags


def main():
    data = yaml.safe_load(DATA_FILE.read_text())
    entries = [e for section in ("companies", "jobportals") for e in data[section]]
    with ThreadPoolExecutor(max_workers=24) as pool:
        results = list(pool.map(check, entries))
    flagged = [r for r in results if r[-1]]
    for name, url, status, final_url, title, flags in sorted(
        flagged, key=lambda r: r[0].casefold()
    ):
        print(f"{' '.join(flags)} {name}: {url} -> {final_url} [{status}] {title}")
    print(f"checked {len(results)} websites, {len(flagged)} flagged")
    return 1 if flagged else 0


if __name__ == "__main__":
    sys.exit(main())
