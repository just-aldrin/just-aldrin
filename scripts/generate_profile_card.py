"""Generate the animated terminal card embedded in the profile README."""

from html import escape
from pathlib import Path


OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-card.svg"

NAME = "Aldrin Bansuelo"
ROLE = "Full-Stack Developer"
STACK = "TypeScript / React / Rust / PHP / SQL"
FOCUS = "Currently building web applications and websites"

DETAIL_X = 318
DETAIL_RIGHT = 870
DETAIL_COLUMNS = 64

# ASCII conversion of Aldrin's public GitHub avatar.
PORTRAIT = (
    "@@@: ;(,``` .  . |@, .       .",
    "=@@/ `!: `'.    .'`' .      /@.  .",
    ".#@@;):x@x.,!!//()))!   . . ,/'",
    " *@#(@@=@+`,*#=)/;/)=+` `)' . `'''",
    "   `:+*'.  @@#!;;,',,x) ;@' . `',.",
    "`  '''``''.=@|,::;::,(@@! ::`;|'.",
    "  `..'` `...x|:!,:,;'|#@/`@@!@@```+",
    " . . .   ...*=,:;,:':=(..```'!!'''=",
    "...     .  `,%+::::;!*;..`..    `.",
    "   .  .      :*);;'!x)  . .  .`. ..",
    "'.          .:%(,;:!x,     ..    ``",
    "!/:`. .  ,@=!=*;:,::=*+(;: ;!   ` :",
    ",`:)' ``|*#x=(;;:','';;/+=);``    `",
    ",`  ''',)%*|!;;;;;,,,,::,:+=;'';,;!",
    "` `.  `)%|!:;,;;,,':,,':,``+x!:;!//",
    "  .   ,=/!!;;;:;,;;::,':,:,,*+,`,',",
    " .   .++!|;!!,;,:;,,',,,,:,`|=/:,,;",
    "``',.(@|:;:!::!:;;::,;,::',',)@)+/)",
    "',,,,x=:!|;!;:::;::',:'',`'';=@(/|(",
    "`::,:+#/(;!,,::;,:,,:,;',:;(%#*!;,'",
    "````',)*x|;:!;;;:::;:,'::';=;'``...",
    "    . .`x!:!;:;:;,;:',:,',,='    .",
    ".   `..:x!:;!:;!;,,;;':',',=`` `  `",
    " ``..` |x:;,:!,:,;,':,,,,,,*' .`  .",
    "  ``. `|#())(+/(/(()/|(((!/x' `````",
)

PALETTE = (
    "#57606a", "#ff7b72", "#7ee787", "#e3b341",
    "#79c0ff", "#d2a8ff", "#76e3ea", "#e6edf3",
)


def terminal_field(label: str, value: str, y: int) -> str:
    """Fill the remaining columns with dots so the values share a right edge."""
    dots = "." * (DETAIL_COLUMNS - len(label) - len(value) - 5)
    return (
        f'<text class="field" x="{DETAIL_X}" y="{y}" '
        f'textLength="{DETAIL_RIGHT - DETAIL_X}" lengthAdjust="spacingAndGlyphs">'
        f'<tspan class="leader">.&#160;</tspan><tspan class="label">{escape(label)}:</tspan>'
        f'<tspan class="leader">&#160;{dots}&#160;</tspan>'
        f'<tspan class="value">{escape(value)}</tspan></text>'
    )


def section_title(title: str, y: int) -> str:
    """Continue the section title with a horizontal rule."""
    rule_x = DETAIL_X + (len(title) + 4) * 9
    return (
        f'<text class="section" x="{DETAIL_X}" y="{y}">- {escape(title)}</text>\n'
        f'<path class="rule" d="M {rule_x} {y - 4} H {DETAIL_RIGHT}" />'
    )


def build_svg() -> str:
    """Render the text on a fixed grid for reliable scaling as an SVG image."""
    # Non-breaking spaces preserve the art when GitHub displays the SVG as an image.
    portrait_columns = max(map(len, PORTRAIT))
    portrait = "\n".join(
        f'    <text class="portrait-row" x="29" y="{34 + index * 14.5}" '
        f'textLength="252" lengthAdjust="spacingAndGlyphs" '
        f'style="animation-delay: {index * 75}ms">'
        f'{escape(line.ljust(portrait_columns)).replace(" ", "&#160;")}</text>'
        for index, line in enumerate(PORTRAIT)
    )
    details = "\n    ".join((
        terminal_field("Role", ROLE, 63),
        terminal_field("Education", "Information Systems, WVSU", 84),
        terminal_field("Stack", STACK, 105),
        terminal_field("Focus", FOCUS, 126),
        section_title("Selected Work", 163),
        terminal_field("Thesis", "ASENXO / DOST SETUP 4.0", 188),
        terminal_field("Studio", "Foreal Solutions", 209),
        terminal_field("Storefronts", "Kapeburak / Mang Kapi Ta", 230),
        section_title("Contact", 267),
        terminal_field("GitHub", "@just-aldrin", 292),
        terminal_field("LinkedIn", NAME, 313),
        terminal_field("Location", "Santa Barbara, Iloilo", 334),
    ))
    palette = "\n".join(
        f'    <rect x="{DETAIL_X + index * 20}" y="362" width="15" height="11" rx="1" fill="{color}" />'
        for index, color in enumerate(PALETTE)
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="402"
     viewBox="0 0 900 402" role="img" aria-labelledby="card-title card-description">
  <title id="card-title">{escape(NAME)}'s terminal profile</title>
  <desc id="card-description">{escape(ROLE)}. Information Systems student at WVSU. Stack: {escape(STACK)}. {escape(FOCUS)}. Selected work: ASENXO, Foreal Solutions, Kapeburak, and Mang Kapi Ta.</desc>
  <style>
    text {{
      font-family: 'Fira Code', 'JetBrains Mono', monospace;
      font-variant-ligatures: none;
    }}
    .identity {{ fill: #dbe7ef; font-size: 18px; }}
    .host {{ fill: #a7cde8; }}
    .section {{ fill: #c2cbd4; font-size: 16px; }}
    .rule {{ fill: none; stroke: #59636e; stroke-width: 1; }}
    .field {{ font-size: 16px; }}
    .label {{ fill: #f1ad76; }}
    .leader {{ fill: #737f8b; }}
    .value {{ fill: #b6dbf5; }}
    .portrait-row {{
      fill: #d6e0e8;
      font-size: 14px;
      opacity: 0.78;
      animation: portrait-sweep 7.4s ease-in-out infinite;
    }}
    .cursor {{
      fill: #f1ad76;
      animation: blink 1.65s step-end infinite;
    }}
    @keyframes portrait-sweep {{
      0%, 27%, 100% {{ opacity: 0.78; }}
      13% {{ opacity: 1; }}
    }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      56% {{ opacity: 0.2; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .cursor, .portrait-row {{ animation: none; }}
    }}
  </style>
  <rect x="0.5" y="0.5" width="899" height="401" rx="14" fill="#0d1117" stroke="#30363d" />
  <rect x="7" y="7" width="886" height="388" rx="10" fill="#181e24" />
  <path d="M 300.5 23 V 379" stroke="#30363d" />
  <g aria-hidden="true">
{portrait}
  </g>
  <g>
    <text class="identity" x="{DETAIL_X}" y="36">[{escape(NAME)}]<tspan class="host">@github</tspan><tspan class="cursor">_</tspan></text>
    <path class="rule" d="M 606 31.5 H {DETAIL_RIGHT}" />
    {details}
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
