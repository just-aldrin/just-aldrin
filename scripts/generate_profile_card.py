"""Generate the SVG terminal card embedded in the profile README."""

from html import escape
from pathlib import Path


OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-card.svg"

NAME = "Aldrin Bansuelo"
ROLE = "Full-Stack Developer"
STACK = "TypeScript / React / Rust / PHP / SQL"
FOCUS = "Currently building web applications and websites"

TERMINAL_ART = (
    ("art-frame", "+-----------------------+"),
    ("art-frame", "| o o o                 |"),
    ("art-frame", "+-----------------------+"),
    ("art-frame", "|                       |"),
    ("art-accent", "|         < / >         |"),
    ("art-frame", "|                       |"),
    ("art-prompt", "|  > _                  |"),
    ("art-frame", "|                       |"),
    ("art-frame", "+-----------------------+"),
)

PALETTE = (
    "#484f58", "#ff7b72", "#7ee787", "#e3b341",
    "#79c0ff", "#d2a8ff", "#76e3ea", "#e6edf3",
)


def build_svg() -> str:
    """Render the card with fixed coordinates for consistent scaling."""
    # SVG image renderers can collapse spaces inside text nodes.
    art = "\n".join(
        f'    <text class="{style}" x="27" y="{68 + index * 16}">'
        f'{escape(line).replace(" ", "&#160;")}</text>'
        for index, (style, line) in enumerate(TERMINAL_ART)
    )
    info = "\n".join(
        f'    <text class="label" x="250" y="{y}">{label}</text>\n'
        f'    <text class="value" x="314" y="{y}">{escape(value)}</text>'
        for label, value, y in (
            ("Role", ROLE, 117),
            ("Stack", STACK, 144),
            ("Focus", FOCUS, 171),
        )
    )
    palette = "\n".join(
        f'    <rect x="{250 + index * 22}" y="190" width="17" height="12" rx="2" fill="{color}" />'
        for index, color in enumerate(PALETTE)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="792" height="228"
     viewBox="0 0 792 228" role="img" aria-labelledby="card-title card-description">
  <title id="card-title">{escape(NAME)}'s terminal profile</title>
  <desc id="card-description">{escape(ROLE)}. Stack: {escape(STACK)}. Focus: {escape(FOCUS)}.</desc>
  <style>
    text {{ font-family: 'Fira Code', 'JetBrains Mono', monospace; }}
    .window-title {{ fill: #8b949e; font-size: 13px; }}
    .art {{ font-size: 12px; }}
    .art-frame {{ fill: #8b949e; }}
    .art-accent {{ fill: #7ee787; }}
    .art-prompt {{ fill: #d2a8ff; }}
    .identity {{ fill: #7ee787; font-size: 23px; font-weight: 700; }}
    .host {{ fill: #8b949e; }}
    .label {{ fill: #79c0ff; font-size: 16px; font-weight: 700; }}
    .value {{ fill: #e6edf3; font-size: 16px; }}
    .cursor {{
      fill: #7ee787;
      animation: blink 1.7s step-end infinite;
    }}
    @keyframes blink {{
      0% {{ opacity: 1; }}
      55% {{ opacity: 0.2; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor {{ animation: none; }}
    }}
  </style>
  <rect x="0.5" y="0.5" width="791" height="227" rx="12" fill="#0d1117" stroke="#30363d" />
  <path d="M 12.5 1 H 779.5 A 11.5 11.5 0 0 1 791 12.5 V 38 H 1 V 12.5 A 11.5 11.5 0 0 1 12.5 1 Z"
        fill="#161b22" />
  <path d="M 1 38.5 H 791 M 225.5 58 V 206" fill="none" stroke="#30363d" />
  <g aria-hidden="true">
    <circle cx="21" cy="19" r="4" fill="#ff7b72" />
    <circle cx="35" cy="19" r="4" fill="#e3b341" />
    <circle cx="49" cy="19" r="4" fill="#7ee787" />
    <text class="window-title" x="68" y="24">~/profile</text>
  </g>
  <g class="art" aria-hidden="true">
{art}
  </g>
  <g>
    <text class="identity" x="250" y="80">[{escape(NAME)}]<tspan class="host">@github</tspan><tspan class="cursor">_</tspan></text>
    <path d="M 250 93.5 H 769" stroke="#30363d" stroke-dasharray="3 4" />
{info}
  </g>
  <g aria-hidden="true">
{palette}
  </g>
</svg>
'''


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_svg(), encoding="utf-8", newline="\n")
    print(f"Generated {OUTPUT}")


if __name__ == "__main__":
    main()
