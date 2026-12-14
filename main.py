import os

ENTRY = (
    "Pocket Archaeology Day: empty one pocket onto a plate and "
    "applaud its oldest crumb, home at last from the sea."
)


def main():
    assert 1 <= len(ENTRY) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
