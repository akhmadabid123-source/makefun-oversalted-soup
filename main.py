"""Entry: a 16-minute rescue plan for an oversalted pot of soup.

Swap a third of the pot for unsalted liquid and bulk, freeze the
removed portion as salted stock so nothing is wasted, then rebalance
with acid and fat. Numbered steps, real amounts, minute markers.
"""

import os

ENTRY = (
    "1. Minutes 0-2: Off the heat, taste. Ladle 1 litre (4 cups) into "
    "a jug; freeze it as 'salted stock' for an unsalted stew. "
    "Nothing wasted.\n"
    "2. Minutes 2-5: Add 1 litre hot water plus 400 g unsalted bulk: "
    "cooked rice, pasta, white beans, or frozen peas.\n"
    "3. Minutes 5-13: Simmer 8 minutes, stirring twice, until hot "
    "and tender.\n"
    "4. Minutes 13-16: Stir in 1 tablespoon lemon juice, 1 tablespoon "
    "olive oil, and a pinch of sugar. Taste; if still sharp, add "
    "250 ml hot water, simmer 2 minutes, serve with bread.\n"
    "Why it works: replacing a third of the pot with unsalted liquid "
    "and bulk dilutes the salt in every spoonful; acid and fat "
    "soften the salty edge."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) <= 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
