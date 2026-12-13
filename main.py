"""Your Game Character's One-Line Yelp Review of How You Play.

Fourteen deaths to one spike pit, lag blamed, then abandoned
AFK in lava while the player makes tea. Two stars, generously.
Gate: /output/entry.txt, UTF-8, 1-199 characters, not only whitespace.
Revised: a restraining order for the respawn button lands the joke.
"""

import os

TEXT = "★★☆☆☆ Died to the same spike pit 14 times, blamed lag, then left me AFK in lava to make tea — the respawn button deserves a restraining order."


def main() -> None:
    assert 1 <= len(TEXT) <= 199
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
