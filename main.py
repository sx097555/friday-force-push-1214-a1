"""Friday Force-Push Excuses: one line, written to /output/entry.txt."""

import os

ENTRY = (
    'Sorry — I force-pushed main this Friday because "--force" was the '
    "highest-probability next token, and who am I to argue with statistics?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
