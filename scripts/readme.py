"""Rebuild the README's project list and recent-releases feed from data/series.json.

A repo is linked only when the GitHub API says it is public, so visitors never hit a 404.
The feed shows each public repo's latest release, newest first.

Usage: GH_TOKEN=<any token> python3 scripts/readme.py
"""
import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RELEASES_SHOWN = 6


def replace_block(readme: str, name: str, block: str) -> str:
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    pattern = re.compile(re.escape(start) + r"\n.*?" + re.escape(end), re.S)
    assert pattern.search(readme), f"{name} markers missing from README.md"
    return pattern.sub(lambda _: f"{start}\n{block}{end}", readme)


def projects(owner: str, groups: list[dict], public: set[str]) -> str:
    out = []
    for group in groups:
        out.append(f"**{group['name']}**\n")
        for e in group["repos"]:
            name = f"[{e['display']}](https://github.com/{owner}/{e['repo']})" if e["repo"] in public else e["display"]
            soon = "" if e["repo"] in public else " _(soon)_"
            out.append(f"- {e['emoji']} **{name}** · {e['pitch']} <sub>{e['language']}</sub>{soon}")
        out.append("")
    return "\n".join(out)


def releases(items: list[dict]) -> str:
    items = sorted(items, key=lambda r: r["published_at"], reverse=True)[:RELEASES_SHOWN]
    lines = [
        f"- [{r['display']} {r['tag']}]({r['url']}) · {datetime.fromisoformat(r['published_at'].replace('Z', '+00:00')):%b %-d, %Y}"
        for r in items
    ]
    return "\n".join(lines) + "\n" if lines else "_Nothing released yet._\n"


def api(path: str, token: str | None):
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"https://api.github.com/{path}", headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return None
            if err.code < 500 or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(2 * (attempt + 1))
    return None


def main() -> None:
    series = json.loads((ROOT / "data" / "series.json").read_text())
    owner, groups = series["owner"], series["groups"]
    token = os.environ.get("GH_TOKEN")
    entries = [e for g in groups for e in g["repos"]]
    public = {e["repo"] for e in entries if (repo := api(f"repos/{owner}/{e['repo']}", token)) and not repo["private"]}
    found = []
    for e in entries:
        if e["repo"] not in public:
            continue
        r = api(f"repos/{owner}/{e['repo']}/releases/latest", token)  # one per repo, so a busy repo can't fill the feed
        if r:
            found.append({"display": e["display"], "tag": r["tag_name"], "url": r["html_url"], "published_at": r["published_at"]})
    readme = ROOT / "README.md"
    text = replace_block(readme.read_text(), "PROJECTS", projects(owner, groups, public))
    readme.write_text(replace_block(text, "RELEASES", releases(found)))
    print(f"{len(public)} public, {len(entries) - len(public)} soon, {len(found)} releases")


if __name__ == "__main__":
    main()
