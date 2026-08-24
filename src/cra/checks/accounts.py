"""Annex I Part I (2)(b): no empty or non-hashed password accounts."""

import os


def run(root, ctx):
    findings = []
    for rel in ("etc/passwd", "etc/shadow"):
        p = os.path.join(root, rel)
        if not os.path.isfile(p):
            continue
        try:
            lines = open(p, "r", errors="replace").read().splitlines()
        except OSError:
            continue
        for line in lines:
            parts = line.split(":")
            if len(parts) < 2:
                continue
            user, pw = parts[0], parts[1]
            if rel.endswith("passwd") and pw == "":
                findings.append("etc/passwd: '%s' has empty password field" % user)
            if rel.endswith("shadow"):
                if pw in ("", "!", "*"):
                    continue  # locked or delegated to shadow
                if not pw.startswith("$"):
                    findings.append("etc/shadow: '%s' has non-hashed password" % user)
    return findings
