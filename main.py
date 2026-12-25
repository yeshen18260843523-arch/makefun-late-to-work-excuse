"""The elevator did this. The elevator always does this."""

import os

ELEVATOR_EXCUSE = (
    "My elevator stopped at every floor to collect coworkers who each "
    "pressed 'just one quick question' on the way."
)


def alibi() -> str:
    if len(ELEVATOR_EXCUSE) > 140:
        raise ValueError("excuse took too many floors to explain")
    return ELEVATOR_EXCUSE


def main() -> None:
    excuse = alibi()
    print(excuse)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as excuse_file:
            excuse_file.write(excuse + "\n")


if __name__ == "__main__":
    main()
