# 🚀 Setup & Automation Overview for `TXPratham/TXPratham`

Everything in this repository is automated with **GitHub Actions** and a unified **Tokyo Night** theme.

## Active Workflows
- **`.github/workflows/snake.yml`** — Generates the animated Snake contribution graph (`github-snake.svg` & `github-snake-dark.svg`) to the `output` branch on every push and every 12 hours.
- **`.github/workflows/profile-3d.yml`** — Generates the **3D Isometric Contribution City** SVGs inside `profile-3d-contrib/` on push and daily at `18:00 UTC`.
- **`.github/workflows/dev-joke.yml`** — Runs `scripts/update_joke.py` every 6 hours to refresh `assets/dev-joke.svg` with a clean English programming joke (Tokyo Night SVG, zero clipping, with built-in fallback jokes).

## First-Time Check
1. Go to **Settings → Actions → General → Workflow permissions** and confirm **Read and write permissions** is enabled.
2. Check the **Actions** tab after pushing — both **Snake** and **3D Contribution City** run automatically on push!
