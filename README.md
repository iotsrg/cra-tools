# cra-tools

Tools for testing products against the EU Cyber Resilience Act (Regulation 2024/2847).

One CLI, `cra`, with subcommands. It works from the attacker side: run a check, get pass/fail against a specific Annex I requirement, with the evidence attached. The `catalog` inside the package maps each requirement to a check and a test procedure. Skills for Claude Code live in `skills/`.

## Install

```bash
pip install -e .
```

## Use

```bash
# extract a firmware image first (binwalk/unblob), then point cra at the rootfs
cra check /path/to/rootfs --fail-on
cra check /path/to/rootfs --sbom sbom.json --output report.json
```

## Checks (`cra check`)

| Check | Annex I | Looks for |
|---|---|---|
| known-vuln | Part I (2)(a) | delegated to Grype / OSV-Scanner (see Notes) |
| elf-hardening | Part I (2)(k) | NX, PIE, stack canary, RELRO on every ELF |
| secrets | Part I (2)(e) | private keys, hardcoded tokens |
| default-accounts | Part I (2)(b) | empty or non-hashed passwords |
| insecure-services | Part I (2)(j) | telnetd/ftpd and autostart entries |
| sbom-present | Part II (1) | a machine-readable SBOM |
| secure-update, CVD | Part I (2)(c), II (5) | manual, procedure printed |

The ELF check is a stdlib checksec, verified against `readelf`. Status is FAIL only when there is evidence; things that need a device are marked MANUAL.

## Layout

```
src/cra/          the cra package (core, checks, commands, reporting)
src/cra/data/     annex1.json, the requirement catalog
skills/           Claude Code skills for CRA work
```

## Notes

SBOM-to-CVE is already handled well by Grype, OSV-Scanner and shieldbom. `cra` does not reinvent it; the `known-vuln` slot calls one of those. The point of `cra` is the firmware-level checks and the Annex I mapping, which those tools do not do.

## License

CC0-1.0. Author: Veerababu (Mr-IoT).
