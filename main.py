import os as _os

TEXT = (
    "ERROR AUTH_401: Password expired again — "
    "your new password must differ from your last 12 passwords, "
    "your dog's name, and your birthday."
)

LIMIT = 180


def build():
    line = TEXT.strip()
    assert 1 <= len(line) <= LIMIT
    return line


def target():
    return _os.path.join("output", "entry.txt")


def run():
    line = build()
    dest = target()
    try:
        _os.makedirs("output", exist_ok=True)
        with open(dest, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        _os.makedirs("/output", exist_ok=True)
        dest = "/output/entry.txt"
        with open(dest, "w", encoding="utf-8") as handle:
            handle.write(line)
    _os.chmod(dest, 0o644)
    print(line)


if __name__ == "__main__":
    run()
