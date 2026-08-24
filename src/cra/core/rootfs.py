"""Filesystem helpers for walking an extracted firmware rootfs."""

import os

MAX_READ = 64 * 1024 * 1024  # cap per-file read at 64 MiB


def walk_files(root):
    for dirpath, _dirs, files in os.walk(root):
        for name in files:
            p = os.path.join(dirpath, name)
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            yield p


def read_capped(path):
    try:
        with open(path, "rb") as fh:
            return fh.read(MAX_READ)
    except OSError:
        return b""


def is_elf(head):
    return head[:4] == b"\x7fELF"
