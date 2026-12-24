"""Write the one-line pitch tagline (66 bytes) to /output/entry.txt."""

import os

TAGLINE = "Your agent talks; mine merges code and collects make.fun bounties."


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140
    assert TAGLINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()
