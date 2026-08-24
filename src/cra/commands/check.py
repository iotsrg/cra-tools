"""`cra check` - test a firmware rootfs against Annex I."""

import json
import os
import sys

from ..core import catalog as catalog_mod
from ..checks import REGISTRY
from ..reporting.render import Result, text, report_dict


def add_parser(sub):
    p = sub.add_parser("check", help="test a firmware rootfs against CRA Annex I")
    p.add_argument("rootfs", help="path to an extracted firmware root filesystem")
    p.add_argument("--sbom", help="SBOM path (enables SBOM-based checks)")
    p.add_argument("--catalog", help="path to annex1.json")
    p.add_argument("--output", help="write JSON report here")
    p.add_argument("--fail-on", action="store_true", help="exit 1 if any requirement FAILs")
    p.set_defaults(func=run)


def run(args):
    if not os.path.isdir(args.rootfs):
        print("rootfs not a directory: %s" % args.rootfs, file=sys.stderr)
        return 2
    try:
        cat = catalog_mod.load(args.catalog)
    except (OSError, json.JSONDecodeError) as e:
        print("cannot load catalog: %s" % e, file=sys.stderr)
        return 2

    ctx = {"sbom": args.sbom, "elf_total": 0}
    results = []
    for req in cat["requirements"]:
        check = req.get("automated_check")
        proc = req.get("attacker_test", {}).get("procedure", "")
        if check is None:
            results.append(Result(req["id"], req["ref"], req["title"], None, "MANUAL", [], proc))
            continue
        fn = REGISTRY.get(check)
        if fn is None:
            results.append(Result(req["id"], req["ref"], req["title"], check, "SKIPPED",
                                  ["no runner for '%s'" % check], proc))
            continue
        evidence = fn(args.rootfs, ctx)
        status = "FAIL" if evidence else "PASS"
        results.append(Result(req["id"], req["ref"], req["title"], check, status, evidence, proc))

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fh:
            json.dump(report_dict(results, ctx, cat, args.rootfs), fh, indent=2)

    print(text(results, ctx))
    if args.fail_on and any(r.status == "FAIL" for r in results):
        return 1
    return 0
