"""The funniest one-line excuse your alarm clock gave for not waking you."""

BEATS = ("I rang.", "You snoozed me into early retirement.")


def excuse() -> str:
    return " ".join(BEATS)


if __name__ == "__main__":
    line = excuse()
    assert "\n" not in line and len(line) <= 140
    print(line)
