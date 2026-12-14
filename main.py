import os

RECIPE = """Orange-Peel Dawn - 10 ml, 40 drops, 20% oils, ready in 48 hours.
You need: 10 ml spray bottle, 8 ml perfumer's alcohol (or 190-proof vodka), dropper.
1. Base first: 4 drops patchouli, 2 vetiver, 4 vanilla, 3 white-musk fragrance oil.
2. Heart: 6 May rose, 4 jasmine, 3 lychee fragrance oil.
3. Top last: 8 Sicilian orange, 6 bergaptene-free bergamot.
4. Top up with the alcohol, shake 30 seconds, rest dark 48 hours, shaking daily.
5. Test on wrist: flat? add 2 orange. Sharp? add 1 vanilla. Rest 1 more day.
Building base-up and adding citrus last keeps the orange sparkle over rose-lychee, drying to patchouli, vetiver, vanilla and white musk. Patch-test first."""


def main():
    # Gate: 1-800 characters. Drops total 40 = 2 ml oils in 8 ml alcohol.
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
