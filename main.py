"""Entry for make.fun bounty: Your Fridge Light Saw Everything at 3 A.M.

Writes one line spoken by the fridge light at 3 a.m. - concrete leftover,
mumbled excuse, breakfast blame, and a turning final clause - to
/output/entry.txt. Gate: UTF-8 text, 1 to 160 characters, single line.
"""

import os

LINE = (
    "3 a.m.: cold lasagna, eaten from the dish, 'it'll go bad anyway' - "
    "and at breakfast he'll blame the dog, who was asleep. I never am."
)


def main():
    assert "\n" not in LINE, "gate: single line"
    assert 1 <= len(LINE) <= 160, f"gate: 1-160 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"[{len(LINE)} chars]")


if __name__ == "__main__":
    main()
