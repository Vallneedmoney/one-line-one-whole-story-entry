import os

# One line, one whole story: six years of practice, one mastered signature,
# and the news that the man it belonged to died in April.
LINE = "I spent six years learning to forge my father's signature, and the day I finally nailed it, the bank told me he'd died in April."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
