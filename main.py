import os

ENTRY = """10 Notes, 1 Small Bottle, 30 Grams: Lavender Over Vanilla-Cedar, Beginner-Safe
An original kitchen-table blend inspired by Libre's public notes, using ready-to-buy fragrance oils.
Top: lavender 1.2g, mandarin 1.0g, blackcurrant 0.4g, petitgrain 0.6g
Heart: orange blossom 1.0g, jasmine 0.8g
Base: musk 0.8g, vanilla 1.2g, cedar 1.0g, ambergris-type oil 0.5g
Carrier: perfumer's alcohol 21.5g (total 30.0g)
1. Weigh base oils into a clean 50ml bottle on a kitchen scale, add heart, then top; swirl gently.
2. Add the alcohol, cap tightly, shake 30 seconds until clear.
3. Rest 7-10 days in a dark cupboard to macerate; shake once daily, then spray lightly.
Patch test: dab one drop inside your elbow, wait 24h; do not use if itching or redness appears."""


def main():
    assert len(ENTRY) <= 800, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
