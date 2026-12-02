# Midnight toast entry for make.fun: emits one toast recipe as UTF-8
# text. The gate wants 1..600 characters and identical bytes per run,
# so the recipe below is a fixed constant with no clocks or randomness.

import os

RECIPE_TITLE = "Midnight Brown-Butter Banana Brioche (one pan, 5 min)"
INGREDIENTS = (
    "Need: 1 thick slice brioche, 1 tbsp butter, 1 small ripe banana, "
    "1 tsp brown sugar, 1/4 tsp cinnamon."
)
STEP_ONE = (
    "1) Melt butter in a small pan on medium until foamy and nutty-gold, "
    "~2 min. Add brioche; toast 1 min per side till crisp-edged and deep "
    "golden. Plate it."
)
STEP_TWO = (
    "2) Same pan: add banana in coins, sprinkle sugar + cinnamon. Cook "
    "60-90 sec undisturbed till undersides go dark and glossy, flip 30 sec."
)
STEP_THREE = (
    "3) Pile coins and all the syrup onto the toast. Eat now: shattering "
    "crust, custardy middle, jammy banana, warm spiced finish."
)

RECIPE_TEXT = "\n".join(
    [RECIPE_TITLE, INGREDIENTS, STEP_ONE, STEP_TWO, STEP_THREE]
)


def check_recipe(text):
    size = len(text)
    if size < 1 or size > 600:
        raise SystemExit("recipe length outside the 1-600 gate")
    if text.strip() == "":
        raise SystemExit("recipe is blank")
    return size


def write_entry():
    check_recipe(RECIPE_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE_TEXT)
        handle.write("\n")


if __name__ == "__main__":
    write_entry()
