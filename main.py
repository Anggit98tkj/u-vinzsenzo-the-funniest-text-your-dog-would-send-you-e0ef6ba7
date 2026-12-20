import os

TEXT = "vet said i'm overweight. i blamed the collar. he weighed it: 2 ounces. please come get me, i'm humiliated."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
