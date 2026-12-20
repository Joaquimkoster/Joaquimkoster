"""Generate the profile banner in the portfolio's dark technical style."""

from html import escape
from math import cos, radians, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "banner.svg"

NAME = "Joaquim Köster"
EYEBROW = "TECHNOLOGY / SCIENCE / CREATIVITY"

BACKGROUND = "#07090A"
TEXT = "#E6EAED"
ACCENT = "#98A3AA"
BORDER = "#252A2E"
MONO = "'Courier New', monospace"


def render_banner():
    """Draw a subtle grid, bold name, and orbital line illustration."""
    name, eyebrow = map(escape, (NAME.upper(), EYEBROW))
    ticks = []
    for angle in range(0, 360, 10):
        theta = radians(angle)
        x1, y1 = 1000 + 111 * cos(theta), 155 + 111 * sin(theta)
        x2, y2 = 1000 + 116 * cos(theta), 155 + 116 * sin(theta)
        ticks.append(f'<path d="M{x1:.2f} {y1:.2f}L{x2:.2f} {y2:.2f}"/>')
    tick_marks = "\n      ".join(ticks)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-labelledby="banner-title banner-description">
  <title id="banner-title">{escape(NAME)}</title>
  <desc id="banner-description">{eyebrow}. Dark background with a subtle grid, bold white typography, and orbital line art.</desc>
  <defs>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#FFFFFF" stroke-opacity="0.045"/>
    </pattern>
    <radialGradient id="glow">
      <stop stop-color="#22292D" stop-opacity="0.65"/>
      <stop offset="1" stop-color="{BACKGROUND}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1200" height="310" fill="{BACKGROUND}"/>
  <ellipse cx="1000" cy="155" rx="350" ry="240" fill="url(#glow)"/>
  <rect width="1200" height="310" fill="url(#grid)"/>
  <rect x="0.5" y="0.5" width="1199" height="309" rx="3" fill="none" stroke="{BORDER}"/>

  <text x="52" y="79" fill="{ACCENT}" font-family="{MONO}" font-size="12" letter-spacing="2.4">&gt; {eyebrow}</text>
  <text x="48" y="155" fill="{TEXT}" font-family="Arial, Helvetica, sans-serif" font-size="65" font-weight="700" letter-spacing="-2.5">{name}</text>
  <text x="52" y="198" fill="{ACCENT}" font-family="{MONO}" font-size="14" letter-spacing="2">EXPLORE. EXPERIMENT. BUILD.</text>
  <path d="M52 236H108" stroke="{TEXT}" stroke-width="2"/>
  <path d="M122 236H776" stroke="{BORDER}"/>

  <g aria-hidden="true" fill="none" stroke="{ACCENT}">
    <g stroke-opacity="0.35" stroke-width="2">{tick_marks}</g>
    <circle cx="1000" cy="155" r="98" stroke-opacity="0.25"/>
    <circle cx="1000" cy="155" r="80" stroke-opacity="0.18" stroke-dasharray="2 3"/>
    <ellipse cx="1000" cy="155" rx="100" ry="35" transform="rotate(-32 1000 155)" stroke-opacity="0.4"/>
    <g transform="translate(1000 155)" stroke="{TEXT}" stroke-width="1.8" stroke-linejoin="round">
      <path d="M0-39L35-19V21L0 41L-35 21V-19ZM-35-19L0 1L35-19M0 1V41"/>
    </g>
    <circle cx="1083" cy="103" r="3" fill="{TEXT}" stroke="none"/>
  </g>
</svg>
'''


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render_banner(), encoding="utf-8")
    print(f"Banner generated: {OUTPUT}")


if __name__ == "__main__":
    main()
