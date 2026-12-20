"""Generate four matching social cards as standalone, dependency-free SVGs."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIRECTORY = ROOT / "assets" / "socials"

BACKGROUND = "#07090A"
TEXT = "#E6EAED"
ACCENT = "#98A3AA"
BORDER = "#252A2E"
MONO = "'Courier New', monospace"

CARDS = (
    (
        "linkedin",
        "LinkedIn",
        '''<rect x="-17" y="-17" width="34" height="34"/>
      <circle cx="-9" cy="-8" r="1.5"/>
      <path d="M-9-1V10M-1 10V-1M-1 3C-1-3 10-3 10 3V10"/>''',
    ),
    (
        "instagram",
        "Instagram",
        '''<rect x="-17" y="-17" width="34" height="34" rx="7"/>
      <circle r="7.5"/><circle cx="10" cy="-10" r="1.5"/>''',
    ),
    (
        "youtube",
        "YouTube",
        '''<rect x="-20" y="-14" width="40" height="28" rx="6"/>
      <path d="M-5-7L8 0L-5 7Z"/>''',
    ),
    (
        "portfolio",
        "Portfolio",
        '''<circle r="17"/><ellipse rx="7" ry="17"/>
      <path d="M-17 0H17M-14-9H14M-14 9H14"/>''',
    ),
)


def render_card(slug, label, icon):
    """Keep every card's frame, icon, divider, and label in fixed positions."""
    label = escape(label)
    display_label = label.upper()
    description = (
        "Visit Joaquim Köster's portfolio."
        if slug == "portfolio"
        else f"Connect with Joaquim Köster on {label}."
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="320" height="96" viewBox="0 0 320 96" role="img" aria-labelledby="{slug}-title {slug}-description">
  <title id="{slug}-title">{label}</title>
  <desc id="{slug}-description">{escape(description)}</desc>
  <defs>
    <pattern id="{slug}-grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="#FFFFFF" stroke-opacity="0.035"/>
    </pattern>
  </defs>
  <rect width="320" height="96" rx="3" fill="{BACKGROUND}"/>
  <rect width="320" height="96" rx="3" fill="url(#{slug}-grid)"/>
  <rect x="0.5" y="0.5" width="319" height="95" rx="3" fill="none" stroke="{BORDER}"/>
  <path d="M80 28V68" fill="none" stroke="{BORDER}"/>
  <g transform="translate(40 48)" fill="none" stroke="{TEXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      {icon}
  </g>
  <text x="103" y="54" fill="{TEXT}" font-family="{MONO}" font-size="17" letter-spacing="1.5">{display_label}</text>
  <path d="M286 54L298 42M289 42H298V51" fill="none" stroke="{ACCENT}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"/>
</svg>
'''


def main():
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    for slug, label, icon in CARDS:
        output = OUTPUT_DIRECTORY / f"{slug}.svg"
        output.write_text(render_card(slug, label, icon), encoding="utf-8")
        print(f"Generated: {output}")


if __name__ == "__main__":
    main()
