import os

TEXT = (
    "5 stars minus one per crumb for the vacuum: it stole my dropped snacks, "
    "out-screams the doorbell, and beat my nose at hunting despite having no nose."
)


def main():
    # Gate: /output/entry.txt, UTF-8, 1..200 chars, one line, non-blank.
    assert 1 <= len(TEXT) <= 200 and "\n" not in TEXT and TEXT.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
