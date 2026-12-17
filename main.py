"""Smart-fridge group-chat line for the make.fun bounty.

Writes one sentence to /output/entry.txt: the message a smart fridge
posts to the family group chat after the fourth 2 AM door opening.
"""

import os

# Final line, chosen over 11 drafted candidates (see RESEARCH notes):
# one complete incident, the exact whispered quote, three precise numbers
# (2:04 a.m., 4th opening, 90 ml), cold-light specificity, and the punch
# saved for the final four words — the smart fridge's own camera.
ENTRY = (
    "Family update — 2:04 a.m., Noah's 4th opening: standing in my cold "
    "light, he drank 90 ml straight from the juice carton, whispered "
    "'we never met,' and forgot my camera."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
