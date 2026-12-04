import os

NAME = "2 a.m. Submissions & the Judge Who Swears He Has No Favorites (It's Me, Right?)"


def main():
    # Hardcoded artifact path required by the competition harness.
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
