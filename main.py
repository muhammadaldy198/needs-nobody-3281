"""Emit the needs-nobody call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin will need 248 years to remine itself; "
    "AI needs nobody."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Years needed, needs nobody.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
