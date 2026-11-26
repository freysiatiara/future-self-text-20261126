"""Write one text message from your future self to /output/entry.txt.

Stdlib only. Resolves the output path from ENTRY_OUTPUT, then
OUTPUT_DIR / MAKEFUN_OUTPUT_DIR joined with entry.txt, then
/output/entry.txt, then the script's own directory. Plain open/write,
no tempfile, chmod 0644. No trailing newline.
"""

import os

LINE = "Future you. That email you marked unread in 2026? I just replied. The guy retired. Twice."


def resolve_output_path():
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        directory = os.environ.get(var)
        if directory:
            return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    text = LINE
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("entry must be 1..200 non-blank characters")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
