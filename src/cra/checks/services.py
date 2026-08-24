"""Annex I Part I (2)(j): no insecure network services enabled by default."""

import os

from ..core.rootfs import walk_files

BAD = ("telnetd", "in.telnetd", "ftpd", "in.ftpd", "tftpd", "rshd", "rlogind")


def run(root, ctx):
    findings = []
    seen = set()
    for p in walk_files(root):
        base = os.path.basename(p)
        if base in BAD and base not in seen:
            seen.add(base)
            findings.append("service binary present: %s" % base)
    for rel in ("etc/inittab", "etc/init.d/rcS", "etc/rc.local"):
        p = os.path.join(root, rel)
        if not os.path.isfile(p):
            continue
        try:
            txt = open(p, "r", errors="replace").read()
        except OSError:
            continue
        for b in BAD:
            if b in txt:
                findings.append("%s autostarts %s" % (rel, b))
    return findings
