# 🚀 Launch Checklist for `TXPratham/TXPratham`

Everything in this folder is pre-configured for **`TXPratham`** with a unified **Tokyo Night** palette. Follow these 4 quick steps to go live:

---

## 1. Push These Files to Your Profile Repo
Your profile repository `TXPratham/TXPratham` already exists on GitHub (`main` branch). Clone it (or copy these files into your local clone) and push:

```bash
git clone https://github.com/TXPratham/TXPratham.git
# Copy README.md, assets/, and .github/ from this folder into the cloned repo
git add .
git commit -m "feat: upgrade profile README with Tokyo Night interactive theme"
git push origin main
```

---

## 2. Enable GitHub Actions Write Permissions
1. Open **https://github.com/TXPratham/TXPratham/settings/actions**
2. Scroll to **Workflow permissions**
3. Select **Read and write permissions** and click **Save**.

---

## 3. Run Pac-Man & 3D Contribution City Once
1. Go to **https://github.com/TXPratham/TXPratham/actions**
2. Select **Generate Pac-Man Contribution Graph** → click **Run workflow** (this creates the `output` branch with your dark/light Pac-Man SVGs).
3. Select **GitHub-Profile-3D-Contrib** → click **Run workflow** (this creates the `profile-3d-contrib/` folder with your 3D isometric SVGs).

Both workflows will then auto-update on a schedule automatically!

---

## 4. Activate Playable Community Chess ♟️
Your `README.md` already has the `<!-- BEGIN CHESS BOARD -->` / `<!-- END CHESS BOARD -->` markers in place. To wire up the live chess engine from [`marcizhu/readme-chess`](https://github.com/marcizhu/readme-chess):

1. Copy these folders/files from `marcizhu/readme-chess` into your `TXPratham/TXPratham` repo:
   - `src/` (the Python chess engine)
   - `img/` (the chess piece SVGs/PNGs)
   - `data/settings.yaml`
   - `requirements.txt`
   - `.github/_workflows/chess.yml` → rename/move it to `.github/workflows/chess.yml`
2. Commit and push to `main`.
3. Open a new Issue on `TXPratham/TXPratham` with the exact title:
   ```text
   Chess: Start new game
   ```
   Within ~15 seconds, the GitHub Action will close the issue and render your live, clickable chess board right inside your profile README!
