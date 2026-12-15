import os

LINE = (
    "Missed the 9 AM call: at 8:52 the crossing guard handed me "
    "her sign and went for tea."
)


def output_path():
    explicit = os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def validate(line):
    assert line.startswith("Missed the 9 AM call")
    assert 1 <= len(line) <= 120
    assert "\n" not in line
    assert line.endswith(".")
    return line


def main():
    path = output_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate(LINE))


if __name__ == "__main__":
    main()
