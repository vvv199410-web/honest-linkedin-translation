import os

ENTRY = (
    "Humbled to announce I got the job my uncle's golf buddy created for me after I failed the interview loop, proving once again that networking beats knowing things."
)


def main():
    assert 1 <= len(ENTRY) <= 240, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
