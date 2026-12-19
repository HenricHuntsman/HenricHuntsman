"""Validate the profile and its linked catalogue without listing additional projects."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CATALOGUE = re.compile(r"docs/PUBLIC-REPOSITORIES-\d{4}-\d{2}-\d{2}\.md")
PROJECT = re.compile(r"https://github\.com/HenricHuntsman/([\w.-]+)")
UPSTREAM = re.compile(r"https://github\.com/[\w.-]+/[\w.-]+")


def check_links(root, doc, text):
    paths = []
    for _, url in LINK.findall(text):
        link = urlsplit(url)
        if link.scheme or link.netloc or not link.path:
            continue
        target = (doc.parent / unquote(link.path)).resolve()
        if not target.is_relative_to(root) or not target.is_file():
            raise ValueError(f"{doc.name} has a missing or invalid file link: {url}")
        paths.append(target)
    return paths


def check(root, public=None):
    root = root.resolve()
    profile = root / "README.md"
    text = profile.read_text(encoding="utf-8")
    links = check_links(root, profile, text)
    catalogues = [p for p in links if CATALOGUE.fullmatch(p.relative_to(root).as_posix())]
    if not catalogues:
        raise ValueError("Profile must link a dated public catalogue")
    current = max(catalogues)
    body = current.read_text(encoding="utf-8")
    links.extend(check_links(root, current, body))
    count = re.search(r"(\d+) selected repositories\b", body)
    seen = set()
    for line_no, line in enumerate(body.splitlines(), 1):
        if not line.startswith("|") or line.startswith(("| Repository |", "| ---")):
            continue
        cols = [cell.strip() for cell in line.split("|")]
        label = f"{current.name} line {line_no}"
        if len(cols) != 5 or cols[0] or cols[-1] or not cols[2]:
            raise ValueError(f"{label} needs a project, description and upstream column")
        link = LINK.fullmatch(cols[1])
        match = PROJECT.fullmatch(link[2]) if link else None
        if not match or not link[1].strip():
            raise ValueError(f"{label} has an invalid repository link")
        name = match[1].lower()
        if name in seen:
            raise ValueError(f"{label} repeats a project")
        seen.add(name)
        upstream = LINK.fullmatch(cols[3])
        if cols[3] != "—" and not (upstream and UPSTREAM.fullmatch(upstream[2])):
            raise ValueError(f"{label} needs an upstream link or an em dash")
        if public is not None:
            if link[2] not in public:
                raise ValueError(f"{label} was absent from the public repository list")
            if public[link[2]] != bool(upstream):
                raise ValueError(f"{label} has inconsistent fork attribution")
    if not seen or not count or int(count[1]) != len(seen):
        raise ValueError("Catalogue count does not match its unique rows")
    print(f"{len(seen)} unique projects and {len(links)} local file links checked")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--public-json", type=Path, help="GitHub public repository array")
    args = parser.parse_args()
    public = None
    if args.public_json:
        items = json.loads(args.public_json.read_text(encoding="utf-8"))
        public = {item["html_url"]: item["fork"] for item in items if item["private"] is False}
    check(ROOT, public)
