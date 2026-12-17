import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha
40g water, 75°C
150g cold whole milk
8g honey or sugar
100g ice

1. Sift matcha into a bowl, add water, whisk in a fast M shape 20 seconds until smooth and lightly frothy.
2. Stir honey into milk; pour over ice in a tall glass.
3. Slowly pour matcha over a spoon's back so it layers on top; stir to drink.
Tip: 75°C water, never boiling (bitter); 1:10 matcha-to-water gives a vivid, pourable layer.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 500
    print(len(written))


if __name__ == "__main__":
    main()
