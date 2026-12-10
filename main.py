"""One Line, One Whole Story — make.fun entry.

Writes one line holding a complete tiny story to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, standard library only, no network.
"""

import os
import tempfile

MAX_CHARS = 240

ENTRY = (
    "Every Sunday, Mara set two plates out of habit, until the morning "
    "she set one, ate slowly, and finally admitted the house was hers again."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} outside gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.chmod(tmp, 0o644)  # grader reads as another user: chmod before rename
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
