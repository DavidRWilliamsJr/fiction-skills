# Preferred Genre Packs (Always Active)

*Reference directory—`scan_prose.py` loads any `genre-*.md` files present in this folder by default (empty out of the box).*

- To set permanent project genres without altering files inside the skill folder, configure `"genre"` in your project's `.fiction-lint.json` (`scan_prose.py --init`).
- To temporarily ignore this folder and scan with `watchlist-core.md` only, pass `--baseline`.
