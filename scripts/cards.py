"""Render a light and a dark SVG card per series repo and rebuild the README's series grid.

A repo counts as public only when the GitHub API says so; private repos show "Building"
and get no link, so visitors never hit a 404.

Usage: GH_TOKEN=<any token> python3 scripts/cards.py
"""
import json
import os
import re
import textwrap
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- SERIES:START -->", "<!-- SERIES:END -->"
W, H = 440, 178
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
THEMES = {
    "light": {"bg": "#ffffff", "border": "#d1d9e0", "title": "#1f2328", "text": "#59636e", "public": "#1a7f37", "building": "#9a6700"},
    "dark": {"bg": "#0d1117", "border": "#3d444d", "title": "#f0f6fc", "text": "#9198a1", "public": "#3fb950", "building": "#d29922"},
}


def wrap(text: str, width: int = 58, lines: int = 3) -> list[str]:
    out = textwrap.wrap(text, width)
    if len(out) > lines:
        out = out[:lines]
        out[-1] = textwrap.shorten(out[-1], width - 1, placeholder="") + "…"
    return out


def card(entry: dict, public: bool, t: dict) -> str:
    label, color = ("Public", t["public"]) if public else ("Building", t["building"])
    pill_w = len(label) * 7 + 30
    pitch = "".join(
        f'<text x="24" y="{96 + i * 19}" font-size="13.5" fill="{t["text"]}">{escape(line)}</text>'
        for i, line in enumerate(wrap(entry["pitch"]))
    )
    aria = escape(f'{entry["display"]}, {entry["repo"]}: {entry["pitch"]}', {'"': "&quot;"})
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{aria}">
  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="10" fill="{t["bg"]}" stroke="{t["border"]}"/>
  <g font-family="{SANS}">
    <text x="22" y="44" font-size="22">{escape(entry["emoji"])}</text>
    <text x="56" y="40" font-size="17" font-weight="600" fill="{t["title"]}">{escape(entry["display"])}</text>
    <text x="56" y="60" font-size="12" fill="{t["text"]}" font-family="{MONO}">{escape(entry["repo"])}</text>
    <rect x="{W - 20 - pill_w}" y="24" width="{pill_w}" height="22" rx="11" fill="none" stroke="{color}"/>
    <circle cx="{W - 20 - pill_w + 13}" cy="35" r="4" fill="{color}"/>
    <text x="{W - 20 - pill_w + 23}" y="39.5" font-size="12" fill="{color}">{label}</text>
    {pitch}
    <text x="24" y="{H - 16}" font-size="12" fill="{t["text"]}" font-family="{MONO}">{escape(entry["language"])} · wave {entry["wave"]}</text>
  </g>
</svg>
"""


def grid(owner: str, entries: list[dict], public: dict[str, bool]) -> str:
    raw = f"https://raw.githubusercontent.com/{owner}/{owner}/main/assets/cards"
    cells = []
    for e in entries:
        imgs = "".join(
            f'<img src="{raw}/{e["repo"]}-{theme}.svg#gh-{theme}-mode-only" width="49%" alt="{escape(e["display"])}: {escape(e["pitch"])}" />'
            for theme in THEMES
        )
        cells.append(f'<a href="https://github.com/{owner}/{e["repo"]}">{imgs}</a>' if public[e["repo"]] else imgs)
    return "<p>\n" + "\n".join(cells) + "\n</p>\n"


def replace_block(readme: str, block: str) -> str:
    pattern = re.compile(re.escape(START) + r"\n.*?" + re.escape(END), re.S)
    assert pattern.search(readme), "series markers missing from README.md"
    return pattern.sub(lambda _: f"{START}\n{block}{END}", readme)


def is_public(owner: str, repo: str, token: str | None) -> bool:
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}", headers=headers)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return not json.load(resp)["private"]
        except urllib.error.HTTPError as err:
            if err.code == 404:
                return False
            if err.code < 500 or attempt == 2:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
        time.sleep(2 * (attempt + 1))
    return False


def main() -> None:
    series = json.loads((ROOT / "data" / "series.json").read_text())
    owner, entries = series["owner"], sorted(series["repos"], key=lambda e: e["wave"])
    token = os.environ.get("GH_TOKEN")
    public = {e["repo"]: is_public(owner, e["repo"], token) for e in entries}
    out = ROOT / "assets" / "cards"
    out.mkdir(parents=True, exist_ok=True)
    for e in entries:
        for theme, t in THEMES.items():
            (out / f'{e["repo"]}-{theme}.svg').write_text(card(e, public[e["repo"]], t))
    readme = ROOT / "README.md"
    readme.write_text(replace_block(readme.read_text(), grid(owner, entries, public)))
    print(f"{sum(public.values())} public, {len(entries) - sum(public.values())} building")


if __name__ == "__main__":
    main()
