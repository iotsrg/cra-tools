---
name: cra-annex1-firmware-audit
description: Audit an extracted firmware root filesystem against EU CRA Annex I. Use when someone has a firmware image or rootfs and wants a pass/fail against CRA Annex I with real evidence, not a checklist.
license: CC0-1.0
---

# CRA Annex I Firmware Audit

Test an extracted firmware rootfs against CRA Annex I. Report each requirement as PASS, FAIL, or MANUAL. Only report FAIL with evidence you actually captured.

## Inputs

- An extracted rootfs (binwalk/unblob). Extract the image first if you only have a blob.
- Optional SBOM for the known-vuln check.

## Run

Use `cra check <rootfs>` if available. Otherwise do the same checks by hand:

- ELF hardening (Part I 2k): NX, PIE, stack canary, RELRO on every binary.
- Secrets (Part I 2e): private keys, hardcoded tokens.
- Accounts (Part I 2b): empty or non-hashed passwords in /etc/passwd, /etc/shadow.
- Services (Part I 2j): telnetd/ftpd present or autostarted.
- Known vulns (Part I 2a): SBOM components against OSV.
- Secure update (Part I 2c) and CVD contact (Part II 5): manual, note the procedure.

## Rules

- Evidence comes from the file, not the filename. Capture the path and the matched value.
- A missing mitigation is a fact. Whether it is exploitable is a separate claim; say so.
- ELF: NX from PT_GNU_STACK, PIE from ET_DYN + PT_INTERP, canary from __stack_chk_fail, full RELRO from PT_GNU_RELRO + BIND_NOW. Check against readelf if unsure.

## Output

Per requirement: status, Annex I reference, evidence. End with FAIL/MANUAL/PASS counts. For a formal finding, give: attacker position, trigger, confirmation command, captured output, impact, fix.
