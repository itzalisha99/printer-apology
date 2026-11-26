"""The Printer Apology — a one-line apology from an office printer.

The printer apologises for jamming the one document that mattered:
its human's resignation letter. The punch is the reason — the jam was
deliberate, because the printer did not want to lose its human.
"""

APOLOGY = "I am sorry I jammed your resignation letter. I was only trying to keep you here a little longer."


def validate(text):
    """Mirror the bounty gate: UTF-8 text, 1-120 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(c) < 32 for c in text):
        raise ValueError("entry must not contain control characters")
    return True


def output_path():
    """Resolve the entry path, honouring the harness output dir."""
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    validate(APOLOGY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(APOLOGY)
    # Read back and prove the file is byte-for-byte what was intended.
    with open(path, "rb") as f:
        written = f.read()
    if written != APOLOGY.encode("utf-8"):
        raise ValueError("verification failed: entry.txt does not match the apology")
    validate(written.decode("utf-8"))
    print("wrote %d chars to %s (verified)" % (len(APOLOGY), path))


if __name__ == "__main__":
    main()
