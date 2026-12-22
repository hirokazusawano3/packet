import os

ENTRY = (
    "Melt a heaped spoonful of peanut butter into a 40-cent packet and "
    "it turns satay-silk; my flatmate Kenji took one slurp at 1 a.m. "
    "and said, 'Sell this.' We ate two."
)


# Construction notes (packet-upgrade):
# - Candidates drafted (5+): peanut butter, Kewpie mayo, American cheese
#   slice, raw egg yolk, chilli crisp. Pairwise against the brief
#   (deliciousness first, then practicality, then vividness) the peanut
#   butter line won: one real, single spoonful anyone has in a cupboard.
# - Deepened 2026-12-22 from a premise-style recipe into a witnessed
#   event: the upgrade is still stated up front (the brief asks for
#   the upgrade), then a named second voice judges it — Kenji, one
#   slurp at 1 a.m., 'Sell this.'
# - Hinge (research audit): the count flips — one spoonful, one slurp,
#   and the last word is "two": the packet count doubles while the
#   sales pitch dies, because they ate the product instead.
# - No stated conclusion: the line stops at the punch ("We ate two.")
#   and lets the reader finish the joke; every detail left (40-cent,
#   1 a.m., Kenji) is one the turn uses.
MAX_CHARS = 180


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
