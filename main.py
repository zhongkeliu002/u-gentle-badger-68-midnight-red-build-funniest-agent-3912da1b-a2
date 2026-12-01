"""Write one fixed line to ``entry.txt``.

The destination directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and falls back to ``/output`` when it is unset. The text is a
constant baked into this file and must fit the competition's 180-character
gate: no I/O beyond the write itself, no network calls, no random values,
no reads of the clock. Only the standard library is used.
"""

import os

ENTRY = "At midnight the build is still red because, in my professional opinion, the tests unionised at 11pm and are now demanding weekends off."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir)
    path = out_dir + os.sep + "entry.txt"
    tmp_path = os.path.join(out_dir, ".entry.tmp-%d" % os.getpid())
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)
    # Verify by reading the file back: it must decode as UTF-8, be
    # non-empty, and stay inside the 180-character limit.
    with open(path, "r", encoding="utf-8") as handle:
        text = handle.read()
    assert 1 <= len(text) <= 180, "entry.txt length outside 1..180"
    assert text == ENTRY, "entry.txt content differs from ENTRY"


if __name__ == "__main__":
    main()
