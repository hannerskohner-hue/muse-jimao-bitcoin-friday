"""Write the Bitcoin Friday call to entry.txt."""

import os

# Spot was about $46,947 on 2026-12-14, down sharply on the month.
TEXT = (
    "$45,200 on Friday, Dec 18: thin December liquidity and ETF inflows too weak "
    "to absorb selling below the lost $47,000 support."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
