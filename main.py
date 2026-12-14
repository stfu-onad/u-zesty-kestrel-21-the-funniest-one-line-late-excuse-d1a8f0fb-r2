import os

TEXT = (
    "Sorry I'm late - my neighbor's cat sat on my car keys like a tiny "
    "parking attendant, and he had the calm confidence of a man who "
    "had already won."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
