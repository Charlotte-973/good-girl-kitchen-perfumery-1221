import os

TEXT = """Good Girl, Inspired — Kitchen Perfume (30 g)
Use cosmetic-grade oil/absolute of each note only, within supplier skin limits; perfumer's alcohol is the unscented carrier, not a note.
Weigh (0.1 g kitchen scale) into a clean dark glass bottle:
Sweet base: almond 0.8 g, tonka bean 0.9 g, vanilla 0.7 g.
Coffee-cacao middle: coffee 0.8 g, cacao 0.6 g.
Bright floral heart: tuberose 1.0 g, jasmine sambac 1.2 g.
Carrier: perfumer's alcohol 24.0 g. Total 30.0 g (20% scent).
1) Tare bottle; add base, then middle, then heart oils. Swirl 30 seconds.
2) Add alcohol, cap, shake gently 1 minute; label with date. Keep from heat/flame.
3) Macerate capped in a cool dark cupboard 14 days: shake 10 seconds daily in week 1, then leave undisturbed, especially the final 48 hours.
Patch test: dab inside elbow, wait 24 hours; wash off and skip it if red, itchy or sore. Never use on broken skin or near eyes. Wear lightly: almond-tonka-vanilla cradles coffee-cacao under tuberose/jasmine sambac."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
