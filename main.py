import os

ENTRY = (
    "Simmer chicken stock with miso, soy, mirin, ginger and garlic, "
    "cook fresh ramen 3 min, top with jammy 6.5-min egg, spring onion, "
    "nori and chili oil, finishing with sizzling garlic-sesame oil."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
