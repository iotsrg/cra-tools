---
name: cra-vuln-report
description: Write a coordinated disclosure or CRA Article 14 report from a confirmed finding. Use when someone has a reproduced vulnerability in a product with digital elements and needs a writeup for a vendor, CSIRT, or ENISA.
license: CC0-1.0
---

# CRA Vulnerability Report

Turn a confirmed finding into a disclosure package. Only confirmed findings, reproduced with evidence, go in a report.

## Before writing

- The finding reproduces from a deterministic trigger, with captured output.
- Novelty checked: no existing CVE for this version, not fixed in a later release, not a known duplicate.

## Structure

1. Title with CWE. No "potentially" or "could be".
2. Target: product, version, hardware rev, app version, artifact SHA256.
3. Attacker position: remote / same-LAN / BLE range / local app / physical.
4. Location: file, offset, or symbol. Mark it inferred if you did not observe it directly.
5. Root cause, one sentence.
6. Data flow: input to sink, traced.
7. Trigger: exact, copy-pasteable.
8. Confirmation: script, one-liner, or manual steps.
9. Evidence: the actual captured output.
10. Impact: what the attacker gets.
11. CVSS 4.0 vector and score. Add the Safety metric for physical IoT.
12. Fix: the minimal correct one; say if it is architectural.

## Article 14 context

The manufacturer, not the reporter, notifies through the ENISA Single Reporting Platform (live since 11 September 2026, portal.cra-srp.enisa.europa.eu) for actively exploited vulns: 24h early warning, 72h notification, final report within 14 days after a fix or mitigation is available. One submission reaches the coordinating CSIRT and ENISA. Anyone may report voluntarily with no added obligation (Article 15, planned for a later SRP phase). This duty applies from 11 September 2026.

## Rules

- Do not claim a vendor was told or a CVE assigned unless it happened.
- Coordinated disclosure by default; no PoC before the agreed window or a shipped fix.
- Lab-safe only; stop memory-corruption PoCs at proof-of-control.
