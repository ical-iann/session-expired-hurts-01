import os

ENTRY = (
    "Your session has expired, please log in again — the two front-row "
    "seats you guarded through checkout for nine minutes just logged "
    "in as someone else."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
