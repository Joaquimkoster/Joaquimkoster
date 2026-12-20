"""Gera o banner editorial do perfil em SVG, sem dependências externas."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "banner.svg"

NAME = "Joaquim Köster"
EYEBROW = "TECHNOLOGY / SCIENCE / CREATIVITY"

BACKGROUND = "#E7DDCD"
TEXT = "#24332D"
ACCENT = "#52665C"


def render_banner():
    """Desenha a moldura, a tipografia e os quatro ícones com vetores nativos."""
    name, eyebrow = map(escape, (NAME, EYEBROW))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-labelledby="banner-title banner-description">
  <title id="banner-title">{name}</title>
  <desc id="banner-description">{eyebrow}. Composição editorial em areia clara, com moldura verde-musgo e ícones de cursor, cubo, programação e planeta.</desc>

  <rect width="1200" height="310" fill="{BACKGROUND}"/>
  <rect x="24.5" y="24.5" width="1151" height="261" fill="none" stroke="{ACCENT}" stroke-width="1"/>

  <g fill="{TEXT}">
    <text x="80" y="111" font-family="'Helvetica Neue', Arial, sans-serif" font-size="13" font-weight="400" letter-spacing="3">{eyebrow}</text>
    <text x="77" y="181" font-family="'EB Garamond', Garamond, 'Palatino Linotype', 'Book Antiqua', P052, Georgia, serif" font-size="68" font-weight="400" letter-spacing="-1.6">{name}</text>
  </g>
  <path d="M80 212H752" fill="none" stroke="{ACCENT}" stroke-width="1"/>

  <!-- Grade de quatro células quadradas; os ícones usam apenas contornos. -->
  <g aria-hidden="true" fill="none" stroke="{ACCENT}">
    <g stroke-width="1">
      <rect x="884" y="51" width="208" height="208"/>
      <path d="M988 51V259M884 155H1092"/>
    </g>

    <g stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <!-- Cursor. -->
      <path transform="translate(936 101)" d="M-17-25V23L-5 12L6 31L15 26L4 7H24Z"/>

      <!-- Cubo. -->
      <g transform="translate(1040 101)">
        <path d="M0-25L24-12V15L0 29L-24 15V-12ZM-24-12L0 2L24-12M0 2V29"/>
      </g>

      <!-- Programação: os sinais são traçados, sem depender de uma fonte. -->
      <path transform="translate(936 207)" d="M-13-17L-29 0L-13 17M13-17L29 0L13 17M6-23L-6 23"/>

      <!-- Planeta com anel orbital. -->
      <g transform="translate(1040 207)">
        <circle r="22"/>
        <ellipse rx="35" ry="10" transform="rotate(-28)"/>
      </g>
    </g>
  </g>
</svg>
"""


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render_banner(), encoding="utf-8")
    print(f"Banner gerado: {OUTPUT}")


if __name__ == "__main__":
    main()
