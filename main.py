# Midnight toast recipe: one slice, four pantry items, written to
# entry.txt for the make.fun gate (UTF-8, 1-600 chars, deterministic).

from os import environ
from pathlib import Path

LOWER = 1
UPPER = 600

LINES = (
    "Midnight Brown-Butter Banana Brioche (one pan, 5 min)",
    "Need: 1 thick slice brioche, 1 tbsp butter, 1 small ripe banana, 1 tsp brown sugar, 1/4 tsp cinnamon.",
    "1) Melt butter in a small pan on medium until foamy and nutty-gold, ~2 min. Add brioche; toast 1 min per side till crisp-edged and deep golden. Plate it.",
    "2) Same pan: add banana in coins, sprinkle sugar + cinnamon. Cook 60-90 sec undisturbed till undersides go dark and glossy, flip 30 sec.",
    "3) Pile coins and all the syrup onto the toast. Eat now: shattering crust, custardy middle, jammy banana, warm spiced finish.",
)

TEXT = "\n".join(LINES)


def emit(folder):
    size = len(TEXT)
    if size < LOWER or size > UPPER:
        raise SystemExit("recipe length outside the 1-600 gate")
    if not TEXT.strip():
        raise SystemExit("recipe is blank")
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT + chr(10), encoding="utf-8")


def run():
    emit(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    run()
