from pathlib import Path
from math import sin, cos, pi, sqrt

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "banner.svg"

# Configuração visual
NAME = "Joaquim Köster"
TAGLINE = "Explore. Experiment. Build."
SUBTITLE = "Technology / Science / Creativity"
ACCENT = "#f05b58"
BG = "#111316"

# Superfície matemática: malha tridimensional projetada em 2D.
def project(u, v):
    r = sqrt(u*u + v*v)
    z = 0.59 * cos(4.4*r) * (1 - 0.20*r)
    return 957 + 117 * (u-v), 161 + 43 * (u+v) - 74*z

def path(points):
    return " ".join(
        ("M" if i == 0 else "L") + f"{x:.2f},{y:.2f}"
        for i, (x, y) in enumerate(points)
    )

grid = []
for k in range(19):
    a = -1 + 2*k/18
    values = [-1 + 2*j/80 for j in range(81)]
    for points in (
        [project(a, t) for t in values],
        [project(t, a) for t in values],
    ):
        grid.append(f'<path d="{path(points)}"/>')

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img">
<title>{NAME} — {TAGLINE}</title>
<defs>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity=".035"/>
  </pattern>
  <clipPath id="clip"><rect x="714" y="35" width="456" height="240" rx="8"/></clipPath>
</defs>
<rect width="1200" height="310" rx="15" fill="{BG}"/>
<rect x="1" y="1" width="1198" height="308" rx="14" fill="url(#grid)" stroke="#30343a"/>
<path d="M52 44H98" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round"/>
<g font-family="Arial, Helvetica, sans-serif">
  <text x="52" y="79" fill="#a8aeb8" font-size="15" letter-spacing="3">PERSONAL LABORATORY</text>
  <text x="48" y="151" fill="#f5f6f8" font-size="64" font-weight="700" letter-spacing="-2">{NAME}</text>
  <text x="52" y="193" fill="{ACCENT}" font-size="24" font-weight="600">{TAGLINE}</text>
  <text x="52" y="232" fill="#b1b5bd" font-size="18">{SUBTITLE}</text>
  <text x="52" y="275" fill="#858d98" font-size="14">joaquimkoster.com</text>
</g>
<g clip-path="url(#clip)">
  <path d="M742 221H1164 M957 45V267" stroke="#ffffff" stroke-opacity=".09" stroke-dasharray="4 7"/>
  <g fill="none" stroke="{ACCENT}" stroke-width="1.15" stroke-opacity=".78">
    {''.join(grid)}
  </g>
</g>
<circle cx="1151" cy="44" r="4" fill="{ACCENT}"/>
<text x="1139" y="277" fill="#858d98" font-family="monospace" font-size="13" text-anchor="end">z = f(x,y)</text>
</svg>
"""
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(svg, encoding="utf-8")
print(f"Banner gerado: {OUTPUT}")
