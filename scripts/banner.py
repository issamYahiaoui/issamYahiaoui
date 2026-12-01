"""Render the animated profile banner in light and dark. Usage: python3 scripts/banner.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = {
    "light": {"title": "#1f2328", "sub": "#59636e", "accent": "#b45309", "muted": "#d1d9e0"},
    "dark": {"title": "#f0f6fc", "sub": "#9198a1", "accent": "#f59e0b", "muted": "#3d444d"},
}
# voice in (waveform bars), agents out (a small graph lighting up in turn)
BARS = [20, 48, 84, 120, 64, 100, 40, 72, 28]
NODES = [(1056, 160), (1118, 104), (1118, 216), (1188, 160)]
EDGES = ["M994 160h54", "M1056 160l62-56", "M1056 160l62 56", "M1118 104l70 56", "M1118 216l70-56"]


def render(t: dict) -> str:
    bars = "".join(
        f'<rect class="bar" style="animation-delay:{i * 0.12:.2f}s" x="{757 + i * 26}" y="{160 - h / 2:.0f}" '
        f'width="6" height="{h}" rx="3"/>'
        for i, h in enumerate(BARS)
    )
    edges = "".join(f'<path class="edge" d="{d}"/>' for d in EDGES)
    nodes = "".join(
        f'<circle class="node" style="animation-delay:{i * 0.4:.1f}s" cx="{x}" cy="{y}" r="10"/>'
        for i, (x, y) in enumerate(NODES)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="320" viewBox="0 0 1280 320" role="img" aria-label="Issam Yahiaoui. AI agents, real-time voice, evals.">
  <style>
    .bar {{ fill: {t['accent']}; transform-box: fill-box; transform-origin: center; animation: talk 1.4s ease-in-out infinite; }}
    .edge {{ fill: none; stroke: {t['accent']}; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 6 8; animation: flow 1.2s linear infinite; }}
    .node {{ fill: {t['muted']}; stroke: {t['accent']}; stroke-width: 3; animation: think 1.6s ease-in-out infinite; }}
    @keyframes talk {{ 0%, 100% {{ transform: scaleY(0.35); }} 50% {{ transform: scaleY(1); }} }}
    @keyframes flow {{ to {{ stroke-dashoffset: -28; }} }}
    @keyframes think {{ 0%, 100% {{ fill: {t['muted']}; }} 40% {{ fill: {t['accent']}; }} }}
    @media (prefers-reduced-motion: reduce) {{ .bar, .edge, .node {{ animation: none; }} }}
  </style>
  <g font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif">
    <text x="64" y="146" font-size="60" font-weight="600" fill="{t['title']}" letter-spacing="-1">Issam Yahiaoui</text>
    <text x="66" y="198" font-size="26" fill="{t['sub']}">AI agents · real-time voice · evals</text>
    <text x="66" y="236" font-size="18" fill="{t['sub']}" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">senior software engineer · 9+ years · UAE</text>
  </g>
  {bars}{edges}{nodes}
</svg>
"""


if __name__ == "__main__":
    for name, theme in THEMES.items():
        (ROOT / "assets" / f"banner-{name}.svg").write_text(render(theme))
    print("banners written")
