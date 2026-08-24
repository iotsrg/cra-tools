"""Annex I Part I (2)(e): no plaintext secrets on the image."""

import os
import re

from ..core.rootfs import walk_files, read_capped

PATTERNS = [
    (re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----"), "private key"),
    (re.compile(rb"AKIA[0-9A-Z]{16}"), "AWS access key id"),
    (re.compile(rb"ghp_[0-9A-Za-z]{36}"), "GitHub token"),
    (re.compile(rb"xox[baprs]-[0-9A-Za-z-]{10,}"), "Slack token"),
]
TEXT_EXT = (".conf", ".cfg", ".ini", ".env", ".sh", ".key", ".pem", ".json", ".xml", ".txt")


def run(root, ctx):
    hits = []
    for p in walk_files(root):
        data = read_capped(p)
        if not data:
            continue
        if len(data) > 2 * 1024 * 1024 and not p.lower().endswith(TEXT_EXT):
            continue
        for rx, label in PATTERNS:
            if rx.search(data):
                hits.append("%s: %s" % (os.path.relpath(p, root), label))
                break
    return hits
