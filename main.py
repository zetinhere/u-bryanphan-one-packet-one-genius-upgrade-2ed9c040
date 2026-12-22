import os

# One sentence, at most 180 characters: a single cheap upgrade, shown by
# what it does in the bowl rather than named in the abstract.
ENTRY = (
    "For pennies, melt one anchovy fillet into the steaming broth: it "
    "vanishes completely, leaving no fishiness, just silky, deep savoury "
    "richness coating every springy, glossy strand."
)


def main():
    assert 1 <= len(ENTRY) <= 180
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
