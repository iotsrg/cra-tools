"""Render results as text or JSON."""

from dataclasses import dataclass, field, asdict
from typing import List, Optional


@dataclass
class Result:
    id: str
    ref: str
    title: str
    check: Optional[str]
    status: str  # PASS | FAIL | MANUAL | SKIPPED
    evidence: List[str] = field(default_factory=list)
    procedure: str = ""


_ORDER = {"FAIL": 0, "MANUAL": 1, "SKIPPED": 2, "PASS": 3}


def text(results, ctx):
    out = ["cra check - EU CRA Annex I", ""]
    for r in sorted(results, key=lambda x: (_ORDER[x.status], x.id)):
        out.append("[%s] %s  %s" % (r.status.ljust(7), r.ref, r.title))
        for e in r.evidence:
            out.append("         - " + e)
        if r.status == "MANUAL":
            out.append("         manual: " + r.procedure)
    fails = sum(1 for r in results if r.status == "FAIL")
    out += [
        "",
        "ELF binaries analysed: %d" % ctx.get("elf_total", 0),
        "FAIL: %d   MANUAL: %d   PASS: %d" % (
            fails,
            sum(1 for r in results if r.status == "MANUAL"),
            sum(1 for r in results if r.status == "PASS"),
        ),
    ]
    return "\n".join(out)


def report_dict(results, ctx, catalog, rootfs):
    return {
        "tool": "cra",
        "command": "check",
        "catalog": catalog.get("schema"),
        "rootfs": rootfs,
        "elf_binaries_analysed": ctx.get("elf_total", 0),
        "results": [asdict(r) for r in results],
    }
