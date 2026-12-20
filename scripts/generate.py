"""Gera o banner do perfil como SVG independente, sem dependências externas."""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "banner.svg"

NAME = "Joaquim Köster"
TAGLINE = "Explore. Experiment. Build."
SUBTITLE = "Technology / Science / Creativity"
WEBSITE = "joaquimkoster.com"

BACKGROUND = "#FFFFFF"
TEXT = "#181818"
BEIGE = "#D6C3AC"
BROWN = "#8C7057"


def render_banner():
    """Combina a tipografia com uma composição orgânica de formas e contornos."""
    name, tagline, subtitle, website = map(
        escape, (NAME, TAGLINE, SUBTITLE, WEBSITE)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="310" viewBox="0 0 1200 310" role="img" aria-labelledby="banner-title banner-description">
  <title id="banner-title">{name} — {tagline}</title>
  <desc id="banner-description">{subtitle}. {website}. Fundo branco, tipografia preta e formas orgânicas em bege e marrom.</desc>

  <rect width="1200" height="310" fill="{BACKGROUND}"/>
  <rect x="0.5" y="0.5" width="1199" height="309" rx="14" fill="none" stroke="{BEIGE}" stroke-opacity="0.5"/>

  <path d="M64 59H96" fill="none" stroke="{BROWN}" stroke-width="2" stroke-linecap="round"/>

  <g fill="{TEXT}" font-family="Inter, 'Helvetica Neue', 'Segoe UI', Arial, sans-serif">
    <text x="61" y="124" font-size="54" font-weight="500" letter-spacing="-1.8">{name}</text>
    <text x="64" y="168" font-size="22" font-weight="400" letter-spacing="0.1">{tagline}</text>
    <text x="64" y="200" font-size="15" font-weight="400" letter-spacing="0.65">{subtitle}</text>
    <text x="64" y="257" font-size="13" font-weight="400" letter-spacing="0.5">{website}</text>
  </g>

  <!-- Forma vazada, traço livre e pequeno seixo: uma composição aberta. -->
  <g aria-hidden="true">
    <g transform="translate(969 153) rotate(28)">
      <path d="M0-104C60-104 90-65 90-10C90 62 37 107-20 107C-70 107-96 70-94 23C-91-39-49-104 0-104Z" fill="{BEIGE}" fill-opacity="0.72"/>
      <path d="M5-65C39-65 53-40 51-8C48 30 22 63-9 66C-38 69-55 46-52 17C-47-23-23-65 5-65Z" fill="{BACKGROUND}"/>
    </g>
    <path d="M914 264C944 245 984 221 1017 179C1050 137 1056 94 1040 63" fill="none" stroke="{BROWN}" stroke-width="1.5" stroke-linecap="round"/>
    <ellipse cx="1090" cy="217" rx="13" ry="22" transform="rotate(32 1090 217)" fill="{BROWN}"/>
  </g>
</svg>
"""


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render_banner(), encoding="utf-8")
    print(f"Banner gerado: {OUTPUT}")


if __name__ == "__main__":
    main()
