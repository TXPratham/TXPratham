"""Generate a crisp, catchy, Tokyo Night SVG dev humor card."""

from html import escape
from pathlib import Path
import random
import sys
import textwrap

OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "dev-joke.svg"

# Curated catchy AI, LLM, Python, SQL & Dev jokes (guaranteed clean & punchy)
CATCHY_JOKES = [
    ("I asked my local LLM to write bug-free code.", "It replied with confidence... and invented 3 new libraries."),
    ("My machine learning model got 99.9% accuracy!", "Turns out it memorized the answers like I did for exams."),
    ("Me: 'I'll fix this in 5 minutes with AI.'", "3 hours later: debugging the AI's confident hallucination."),
    ("Why did the SQL query walk into a bar?", "It joined two tables and immediately caused a scene."),
    ("Programmer (noun):", "A creature that turns caffeine and Stack Overflow into 'works on my machine.'"),
    ("My code doesn't have bugs.", "It just develops unexpected personality traits in production."),
    ("Why did the neural network break up with the dataset?", "It felt there was too much bias in the relationship."),
    ("99 little bugs in the code, 99 little bugs...", "Patch one down, push it live — 127 little bugs in the code."),
    ("I trained a model to predict my sleep schedule.", "It returned NaN and crashed."),
    ("Why do programmers hate nature?", "Way too many bugs and zero documentation."),
    ("A SQL query goes up to two tables and asks:", "'Mind if I JOIN you?'"),
    ("Git commit message at 10 AM: 'feat: clean architecture'", "Git commit message at 2 AM: 'pls work i beg you'"),
    ("What's the difference between AI and ML?", "If it's in Python, it's ML. If it's on a pitch deck, it's AI."),
    ("Why did the developer go broke?", "Because they used up all their cache."),
    ("Debugging is like being a detective in a crime movie", "where you are also the murderer."),
    ("Me running Ollama on my laptop:", "Free local AI — and a bonus space heater for winter."),
    ("Why do Java developers wear glasses?", "Because they don't C#."),
    ("There are only 10 types of people in this world:", "Those who understand binary, and those who don't."),
]


def wrap_lines(text: str, width: int = 62) -> list[str]:
    return textwrap.wrap(text, width=width) or [text]


def build_svg(setup: str, punchline: str) -> str:
    s_lines = wrap_lines(setup, width=60)
    p_lines = wrap_lines(punchline, width=60)

    line_height = 24
    header_height = 38
    body_top = header_height + 30
    gap = 12
    total_height = body_top + len(s_lines) * line_height + gap + len(p_lines) * line_height + 24

    s_tspans = []
    for i, line in enumerate(s_lines):
        dy = "0" if i == 0 else str(line_height)
        s_tspans.append(f'<tspan x="28" dy="{dy}">{escape(line)}</tspan>')

    p_start_y = body_top + len(s_lines) * line_height + gap
    p_tspans = []
    for i, line in enumerate(p_lines):
        dy = "0" if i == 0 else str(line_height)
        prefix = '<tspan fill="#9ece6a" font-weight="700">&gt; </tspan>' if i == 0 else ""
        p_tspans.append(f'<tspan x="28" dy="{dy}">{prefix}{escape(line)}</tspan>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="{total_height}" viewBox="0 0 680 {total_height}" role="img" aria-label="Daily Dev Humor">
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
  <!-- Card shell -->
  <rect x="2" y="2" width="676" height="{total_height - 4}" rx="12" fill="url(#cardBg)" stroke="url(#accentBorder)" stroke-width="2"/>
  <!-- Terminal header bar -->
  <path d="M 14 2 H 666 Q 678 2 678 14 V {header_height} H 2 V 14 Q 2 2 14 2 Z" fill="#16161e"/>
  <line x1="2" y1="{header_height}" x2="678" y2="{header_height}" stroke="#414868" stroke-width="1"/>
  <circle cx="22" cy="20" r="5" fill="#f7768e"/>
  <circle cx="38" cy="20" r="5" fill="#e0af68"/>
  <circle cx="54" cy="20" r="5" fill="#9ece6a"/>
  <text x="72" y="24" font-family="'Fira Code', 'Consolas', monospace" font-size="12" font-weight="600" fill="#a9b1d6">~/dev-humor.sh</text>
  <!-- Pill badge -->
  <rect x="574" y="10" width="88" height="20" rx="10" fill="#292e42" stroke="#7aa2f7" stroke-width="1"/>
  <text x="618" y="24" text-anchor="middle" font-family="'Fira Code', 'Consolas', monospace" font-size="10" font-weight="700" fill="#7dcfff">AI BYTE</text>
  <!-- Setup -->
  <text x="28" y="{body_top}" font-family="'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif" font-size="17" font-weight="600" fill="#7dcfff">
    {"".join(s_tspans)}
  </text>
  <!-- Punchline -->
  <text x="28" y="{p_start_y}" font-family="'Segoe UI', Ubuntu, Helvetica, Arial, sans-serif" font-size="16" font-weight="500" fill="#bb9af7">
    {"".join(p_tspans)}
  </text>
</svg>
'''


def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1] == "--featured":
        setup, punchline = CATCHY_JOKES[0]
    else:
        setup, punchline = random.choice(CATCHY_JOKES)
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(build_svg(setup, punchline), encoding="utf-8")
    print(f"Updated {OUT_PATH}: {setup} | {punchline}")


if __name__ == "__main__":
    main()
