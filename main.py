import os

ENTRY = """Midnight Peanut-Chili Noodles (1 hungry cook, 8 min, 1 pot) — salty, tangy, spicy
Need: 85g instant ramen; 2 Tbsp peanut butter; 1 Tbsp soy sauce; 2 tsp rice vinegar; 1 tsp sugar; 1-2 tsp chili crisp; 1/2 tsp garlic powder.
1. Boil 750ml water; cook ramen 2.5-3 min, until springy, not soft.
2. Meanwhile, whisk everything else in your eating bowl.
3. Save 120ml hot noodle water; drain noodles.
4. Whisk 60ml water into sauce until glossy and pourable, adding more 1 Tbsp at a time if thick.
5. Toss noodles in sauce 30 seconds; rest 1 min to soak it up.
Swaps: white vinegar for rice vinegar, plus a pinch more sugar; or 1/2 tsp chili flakes + 1 tsp oil for chili crisp.
Pro tip: Peanut sauce seizes into clumps on dry noodles. Loosen it with hot noodle water first; if grainy, whisk in another splash of hot water, never oil."""


def main():
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    assert len(ENTRY) <= 1000
    assert ENTRY.count("\n") >= 5
    for marker in ("Need:", "1.", "5.", "Pro tip:"):
        assert marker in ENTRY, marker
    # Exact ratios and timings must survive any future edit of the card.
    for exact in ("85g", "2 Tbsp peanut butter", "750ml", "2.5-3 min", "120ml", "60ml"):
        assert exact in ENTRY, exact
    assert ENTRY == ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
