"""Generate four matching social cards as standalone, dependency-free SVGs."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIRECTORY = ROOT / "assets" / "socials"

BACKGROUND = "#E7DDCD"
TEXT = "#24332D"
ACCENT = "#52665C"
SERIF = "'EB Garamond', Garamond, 'Palatino Linotype', 'Book Antiqua', P052, Georgia, serif"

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
    description = (
        "Visit Joaquim Köster's portfolio."
        if slug == "portfolio"
        else f"Connect with Joaquim Köster on {label}."
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="320" height="96" viewBox="0 0 320 96" role="img" aria-labelledby="{slug}-title {slug}-description">
  <title id="{slug}-title">{label}</title>
  <desc id="{slug}-description">{escape(description)}</desc>
  <rect width="320" height="96" fill="{BACKGROUND}"/>
  <rect x="0.5" y="0.5" width="319" height="95" fill="none" stroke="{ACCENT}" stroke-width="1"/>
  <path d="M84 24V72" fill="none" stroke="{ACCENT}" stroke-width="1"/>
  <g transform="translate(42 48)" fill="none" stroke="{ACCENT}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      {icon}
  </g>
  <text x="202" y="57" text-anchor="middle" fill="{TEXT}" font-family="{SERIF}" font-size="27" font-weight="400">{label}</text>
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
