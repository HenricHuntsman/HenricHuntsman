"""Fetch an exact public-repository metadata snapshot for catalogue checks.

No token, HTTP response body or private repository metadata is written to logs.
A network, API, or schema error fails the check rather than producing an empty list.
"""
import argparse
import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = "https://api.github.com/users/HenricHuntsman/repos"
PAGE_SIZE = 100
MAX_PAGES = 100


def fetch_public(token=None, opener=urlopen):
    rows = []
    seen = set()
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "DragonHub-catalogue-check", "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for page in range(1, MAX_PAGES + 1):
        req = Request(f"{ROOT}?type=owner&per_page={PAGE_SIZE}&page={page}", headers=headers)
        try:
            with opener(req, timeout=20) as response:
                items = json.load(response)
        except HTTPError as exc:
            raise ValueError(f"GitHub returned HTTP {exc.code} for public repository page {page}") from None
        except (URLError, TimeoutError, OSError, ValueError):
            raise ValueError(f"Could not read valid GitHub JSON for public repository page {page}") from None
        if not isinstance(items, list) or len(items) > PAGE_SIZE:
            raise ValueError(f"Unexpected GitHub response shape on page {page}")
        for item in items:
            if not isinstance(item, dict) or type(item.get("private")) is not bool:
                raise ValueError(f"Missing visibility metadata on page {page}")
            if item["private"]:
                continue
            url = item.get("html_url")
            if not isinstance(url, str) or not url.startswith("https://github.com/HenricHuntsman/") or type(item.get("fork")) is not bool:
                raise ValueError(f"Invalid public repository metadata on page {page}")
            if url in seen:
                raise ValueError(f"Duplicate public repository metadata on page {page}")
            seen.add(url)
            rows.append({"html_url": url, "fork": item["fork"], "private": False})
        if len(items) < PAGE_SIZE:
            if not rows:
                raise ValueError("GitHub returned no public repositories")
            return rows
    raise ValueError("GitHub public repository pagination exceeded its safety limit")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        rows = fetch_public(os.environ.get("GH_TOKEN"))
        args.output.write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    except (ValueError, OSError) as exc:
        parser.exit(1, f"Public repository fetch failed: {exc}\n")
    print(f"Fetched {len(rows)} public repository records")


if __name__ == "__main__":
    main()
