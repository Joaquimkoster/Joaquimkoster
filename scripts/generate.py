"""Generate the profile banner and interest grid as dependency-free SVGs."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "banner.svg"
INTERESTS_OUTPUT = ROOT / "assets" / "interests.svg"

NAME = "Joaquim Köster"
EYEBROW = "TECHNOLOGY / SCIENCE / CREATIVITY"

BACKGROUND = "#F5EFE3"
TEXT = "#171717"
BROWN = "#71533C"
INTERESTS_TEXT = "#181614"
INTERESTS_BROWN = "#8B7055"
SERIF = "'EB Garamond', Garamond, 'Palatino Linotype', 'Book Antiqua', P052, Georgia, serif"


def render_banner():
    """Draw the frame, typography, and four icons with native vectors."""
    name, eyebrow = map(escape, (NAME, EYEBROW))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-labelledby="banner-title banner-description">
  <title id="banner-title">{name}</title>
  <desc id="banner-description">{eyebrow}. An ivory editorial composition with a brown frame and cursor, cube, code, and planet icons.</desc>

  <rect width="1200" height="310" fill="{BACKGROUND}"/>
  <rect x="24.5" y="24.5" width="1151" height="261" fill="none" stroke="{BROWN}" stroke-width="1"/>

  <g fill="{TEXT}">
    <text x="80" y="111" font-family="'Helvetica Neue', Arial, sans-serif" font-size="13" font-weight="400" letter-spacing="3">{eyebrow}</text>
    <text x="77" y="181" font-family="{SERIF}" font-size="68" font-weight="400" letter-spacing="-1.6">{name}</text>
  </g>
  <path d="M80 212H752" fill="none" stroke="{BROWN}" stroke-width="1"/>

  <!-- Four square cells with outline-only icons. -->
  <g aria-hidden="true" fill="none" stroke="{BROWN}">
    <g stroke-width="1">
      <rect x="884" y="51" width="208" height="208"/>
      <path d="M988 51V259M884 155H1092"/>
    </g>

    <g stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <!-- Cursor. -->
      <path transform="translate(936 101)" d="M-17-25V23L-5 12L6 31L15 26L4 7H24Z"/>

      <!-- Cube. -->
      <g transform="translate(1040 101)">
        <path d="M0-25L24-12V15L0 29L-24 15V-12ZM-24-12L0 2L24-12M0 2V29"/>
      </g>

      <!-- Code symbols are drawn as paths, independent of fonts. -->
      <path transform="translate(936 207)" d="M-13-17L-29 0L-13 17M13-17L29 0L13 17M6-23L-6 23"/>

      <!-- Planet with an orbital ring. -->
      <g transform="translate(1040 207)">
        <circle r="22"/>
        <ellipse rx="35" ry="10" transform="rotate(-28)"/>
      </g>
    </g>
  </g>
</svg>
"""


def interest_icons():
    """Return eight original line drawings in their reading order."""
    cube = "M0-31L27-16V16L0 31L-27 16V-16ZM-27-16L0 0L27-16M0 0V31"
    return (
        ("Full Stack", '''<rect x="-37" y="-28" width="74" height="56" rx="3"/>
        <path d="M-37-14H37M-28-21H-26M-20-21H-18M-12-21H-10M-13-3L-23 7L-13 17M13-3L23 7L13 17M4-5L-4 19"/>'''),
        ("Artificial Intelligence", f'''<path d="M-30-24L0-16M-30-24L0 16M-30 0L0-16M-30 0L0 16M-30 24L0-16M-30 24L0 16M0-16L30 0M0 16L30 0"/>
        <g fill="{BACKGROUND}"><circle cx="-30" cy="-24" r="5"/><circle cx="-30" cy="0" r="5"/><circle cx="-30" cy="24" r="5"/><circle cx="0" cy="-16" r="5"/><circle cx="0" cy="16" r="5"/><circle cx="30" cy="0" r="5"/></g>'''),
        ("Scientific Computing", f'''<path d="M-32-30V29H36M-36-19H-32M-36-3H-32M-36 13H-32M-16 29V33M0 29V33M16 29V33"/>
        <path d="M-25 20C-14 19-15-5-4-5S10 12 17-7S26-25 32-25"/>
        <g fill="{BACKGROUND}"><circle cx="-4" cy="-5" r="3"/><circle cx="17" cy="-7" r="3"/><circle cx="32" cy="-25" r="3"/></g>'''),
        ("3D Modeling", f'<path d="{cube}"/>'),
        ("Game Development", '''<path d="M-18-20H18C29-20 34-10 38 13C41 29 30 33 22 21L13 11H-13L-22 21C-30 33-41 29-38 13C-34-10-29-20-18-20Z"/>
        <path d="M-22-9V5M-29-2H-15M-5 3H5"/><circle cx="19" cy="-8" r="3"/><circle cx="27" cy="0" r="3"/>'''),
        ("Simulations", f'''<path d="M-38-24C-18-24-19-10 0-10S19-24 38-24M-38 0C-19 0-17 9 0 9S19 0 38 0M-38 24C-18 24-18 31 0 27S19 17 38 20"/>
        <path d="M32-28L38-24L32-20M32-4L38 0L32 4M33 15L38 20L32 23"/>
        <g fill="{BACKGROUND}"><circle cx="-23" cy="-20" r="3"/><circle cx="1" cy="9" r="3"/><circle cx="20" cy="20" r="3"/></g>'''),
        ("Digital Twins", f'''<path d="M-4-9H1V9H4"/>
        <path transform="translate(-22 -9) scale(0.65)" d="{cube}"/>
        <path transform="translate(22 9) scale(0.65)" d="{cube}"/>'''),
        ("Server Infrastructure", '''<rect x="-29" y="-33" width="58" height="66" rx="3"/>
        <path d="M-29-11H29M-29 11H29M-4-22H18M-4 0H18M-4 22H18"/>
        <circle cx="-18" cy="-22" r="3"/><circle cx="-18" cy="0" r="3"/><circle cx="-18" cy="22" r="3"/>'''),
    )


def render_interests():
    """Arrange eight centered icons and labels in a four-column, two-row grid."""
    icons = interest_icons()
    cells = []
    for index, (label, icon) in enumerate(icons):
        column, row = index % 4, index // 4
        center_x = 24.5 + (column + 0.5) * 287.75
        icon_y = 112 + row * 215.5
        label_y = 188 + row * 215.5
        cells.append(f'''    <g role="group" aria-label="{escape(label)}">
      <g transform="translate({center_x} {icon_y})" fill="none" stroke="{INTERESTS_BROWN}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        {icon}
      </g>
      <text x="{center_x}" y="{label_y}" text-anchor="middle">{escape(label)}</text>
    </g>''')
    labels = escape(", ".join(label for label, _ in icons))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="480" viewBox="0 0 1200 480" role="img" aria-labelledby="interests-title interests-description">
  <title id="interests-title">Areas of interest</title>
  <desc id="interests-description">Eight custom line icons in a four-column, two-row grid: {labels}.</desc>
  <rect width="1200" height="480" fill="{BACKGROUND}"/>
  <g fill="none" stroke="{INTERESTS_BROWN}" stroke-width="1" stroke-opacity="0.65" aria-hidden="true">
    <rect x="24.5" y="24.5" width="1151" height="431"/>
    <path d="M312.25 24.5V455.5M600 24.5V455.5M887.75 24.5V455.5M24.5 240H1175.5"/>
  </g>
  <g fill="{INTERESTS_TEXT}" font-family="{SERIF}" font-size="23" font-weight="400">
{chr(10).join(cells)}
  </g>
</svg>
'''


def main():
    for output, render in (
        (OUTPUT, render_banner),
        (INTERESTS_OUTPUT, render_interests),
    ):
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(render(), encoding="utf-8")
        print(f"Generated: {output}")


if __name__ == "__main__":
    main()
