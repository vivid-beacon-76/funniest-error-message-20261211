from os import environ as _env, makedirs as _mkdirs, chmod as _chmod

CODE = "Error 440"
BODY = (
    "Your password expired 41,203 minutes ago, Dave \u2014 "
    "the new one can't match your last 12, "
    "and 'Password123!' is already taken by you."
)
LINE = CODE + ": " + BODY
MAX_WORDS = 25
MAX_LEN = 180

assert LINE == LINE.strip()


def emit():
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_LEN, "line must be 1-180 chars"
    assert len(line.split()) <= MAX_WORDS, "at most 25 words"
    out = _env.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        _mkdirs(out, exist_ok=True)
        path = out + "/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line)
        _chmod(path, 0o644)
    except OSError:
        _mkdirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    emit()
