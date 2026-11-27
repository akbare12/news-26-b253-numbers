#!/usr/bin/env python3
"""Entry point for news-image-20261126, account b253 (Trio A, numbers).

The graded program is deliberately tiny and standard-library only:
it copies the pre-rendered front page (entry.png, drawn at build
time by gen.py with Pillow) into the grader's output directory.

Why a copy instead of drawing here: the grader runs with the
standard library only, so Pillow is not available at grade time.
The image itself is committed in this repository next to this file.

Copy rules that matter (learned from earlier rejections):
  * use shutil.copyfile directly onto the destination path;
  * never use tempfile.mkstemp + os.replace (mkstemp makes mode
    0600, and the scorer, running as another user, cannot read it);
  * set the destination mode to 0o644 explicitly after the copy,
    because this VM's umask (0007) would otherwise leave 0660.
"""
import os
import shutil


# The image lives beside this file in the repository.  The grader
# mounts the repository read-only at /bot and gives us a writable
# output directory through MAKEFUN_OUTPUT_DIR.
HERE = os.path.dirname(os.path.abspath(__file__))
SRC_NAME = "entry.png"


def output_dir():
    """Return the writable output directory for this run.

    The grader sets MAKEFUN_OUTPUT_DIR; locally it defaults to
    a plain "out" directory next to the working directory.
    """
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not out:
        out = "out"
    return out


def destination():
    """Full path of the file the judge will read."""
    return os.path.join(output_dir(), "entry.png")


def source():
    """Full path of the committed front-page image."""
    return os.path.join(HERE, SRC_NAME)


def main():
    src = source()
    dst = destination()
    if not os.path.isfile(src):
        raise SystemExit("missing committed image: " + src)
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Direct copy: the destination keeps a readable mode and the
    # bytes are identical to the committed image, so both grader
    # runs produce exactly the same file, byte for byte.
    shutil.copyfile(src, dst)
    # Explicit world-readable mode (see module docstring: the VM
    # umask would otherwise leave the copy at 0660 and the
    # scorer, running as a different user, could not read it).
    os.chmod(dst, 0o644)
    # Sanity check the copy before we report success.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copy size mismatch: " + dst)
    if oct(os.stat(dst).st_mode & 0o777) != "0o644":
        raise SystemExit("copy mode is not 0644: " + dst)
    print("wrote " + dst + " (" + str(os.path.getsize(dst)) + " bytes)")


if __name__ == "__main__":
    main()
