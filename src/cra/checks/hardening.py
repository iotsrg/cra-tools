"""Annex I Part I (2)(k): exploit mitigation on shipped binaries."""

import os

from ..core import elf
from ..core.rootfs import walk_files, read_capped, is_elf


def run(root, ctx):
    weak = []
    total = 0
    for p in walk_files(root):
        data = read_capped(p)
        if not data or not is_elf(data):
            continue
        h = elf.parse(p, data)
        if h is None:
            continue
        total += 1
        miss = h.missing()
        if miss:
            weak.append("%s: missing %s" % (os.path.relpath(p, root), ", ".join(miss)))
    ctx["elf_total"] = total
    return weak
