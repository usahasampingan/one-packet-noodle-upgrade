import os

ENTRY = (
    "Bloom the seasoning sachet in a spoonful of smoking sesame oil first: "
    "it hisses, turns brick-red and perfumed, and the broth that follows "
    "tastes slow-simmered, not instant."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
