"""Generate a crisp, unclipped, Tokyo Night SVG dev joke card."""

from html import escape
import json
from pathlib import Path
import random
import textwrap
from urllib.request import Request, urlopen

OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "dev-joke.svg"
JOKE_API = "https://v2.jokeapi.dev/joke/Programming?safe-mode&type=twopart"

FALLBACK_JOKES = [
    ("Why do programmers prefer dark mode?", "Because light attracts bugs."),
    ("Why was the developer unhappy at their job?", "They wanted arrays."),
    ("Why do Java developers wear glasses?", "Because they don't C#."),
    ("How many programmers does it take to change a light bulb?", "None. That's a hardware problem."),
    ("Why did the SQL query break up with the table?", "It found someone with better relations."),
    ("What's a programmer's favorite hangout place?", "Foo Bar."),
    ("Why did the AI go to therapy?", "Too many unresolved weights."),
    ("Why do they call it hyper terminal?", "Too much Java."),
]


def fetch_joke() -> tuple[str, str]:
    try:
        req = Request(JOKE_API, headers={"User-Agent": "TXPratham-Profile-Joke/1.0"})
        with urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        setup = str(data.get("setup", "")).strip()
        delivery = str(data.get("delivery", "")).strip()
        if setup and delivery and setup.isascii() and delivery.isascii():
            return setup, delivery
    except Exception:
        pass
    return random.choice(FALLBACK_JOKES)


def wrap_lines(text: str, width: int = 62) -> list[str]:
    lines = textwrap.wrap(text, width=width)
    return lines or [text]


def build_svg(setup: str, delivery: str) -> str:
    q_lines = wrap_lines(f"Q. {setup}", width=64)
    a_lines = wrap_lines(f"A. {delivery}", width=64)

    line_height = 24
    padding_top = 42
    gap = 12
    total_height = padding_top + len(q_lines) * line_height + gap + len(a_lines) * line_height + 24

    y = padding_top
    q_tspans = []
    for i, line in enumerate(q_lines):
        dy = "0" if i == 0 else str(line_height)
        prefix = '<tspan fill="#7aa2f7" font-weight="700">Q. </tspan>' if i == 0 else ""
        content = escape(line[3:] if i == 0 else line)
        q_tspans.append(f'<tspan x="28" dy="{dy}">{prefix}{content}</tspan>')
    y += len(q_lines) * line_height + gap

    a_tspans = []
    for i, line in enumerate(a_lines):
        dy = "0" if i == 0 else str(line_height)
        prefix = '<tspan fill="#9ece6a" font-weight="700">A. </tspan>' if i == 0 else ""
        content = escape(line[3:] if i == 0 else line)
        a_tspans.append(f'<tspan x="28" dy="{dy}">{prefix}{content}</tspan>')

    a_start_y = padding_top + len(q_lines) * line_height + gap

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="{total_height}" viewBox="0 0 680 {total_height}" role="img" aria-label="Random Dev Joke">
  <defs>
    <linearGradient id="cardBg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1a1b26"/>
      <stop offset="100%" stop-color="#24283b"/>
    </linearGradient>
    <linearGradient id="accentBorder" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#7aa2f7"/>
      <stop offset="50%" stop-color="#7dcfff"/>
      <stop offset="100%" stop-color="#bb9af7"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="676" height="{total_height - 4}" rx="12" fill="url(#cardBg)" stroke="url(#accentBorder)" stroke-width="2"/>
  <rect x="2" y="2" width="6" height="{total_height - 4}" rx="3" fill="url(#accentBorder)"/>
  <text x="28" y="{padding_top}" font-family="'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif" font-size="16" font-weight="600" fill="#7dcfff">
    {"".join(q_tspans)}
  </text>
  <text x="28" y="{a_start_y}" font-family="'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif" font-size="16" font-weight="500" fill="#bb9af7">
    {"".join(a_tspans)}
  </text>
</svg>
'''


def main() -> None:
    setup, delivery = fetch_joke()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(build_svg(setup, delivery), encoding="utf-8")
    print(f"Updated {OUT_PATH}: {setup} -> {delivery}")


if __name__ == "__main__":
    main()
