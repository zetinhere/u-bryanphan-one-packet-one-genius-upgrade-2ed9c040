import os

ENTRY = (
    "For pennies, mash one anchovy fillet into the steaming broth and "
    "let it melt away: no fishiness, just silky, deep savoury richness "
    "clinging to every springy, glossy strand."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
