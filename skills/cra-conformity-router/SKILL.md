---
name: cra-conformity-router
description: Work out a product's CRA class (default, important Class I or II, critical) and its conformity assessment route. Use when someone describes a product with digital elements and asks which CRA tier it is in or whether it can self-assess.
license: CC0-1.0
---

# CRA Conformity Router

Given a product, work out its CRA tier and route. State your assumptions. This is orientation, not a formal assessment.

## In scope?

A product with digital elements is hardware or software (and any remote processing it needs) that connects to a device or network and is sold in the EU. Out: medical devices, vehicles, aviation, marine, and pure SaaS (that is NIS2). Non-commercial open source is out.

## Class and route

- Default (most consumer IoT, general software): self-assessment, Module A.
- Important Class I (identity/access management, browsers, password managers, anti-malware, VPNs, SIEM, boot managers, PKI, operating systems, routers/modems/switches, MCUs/MPUs with security functions, smart home security products, connected toys, health/child wearables): Module A only if harmonised standards, common specifications, or a certification scheme ("substantial" or higher) are fully applied; otherwise a notified body.
- Important Class II (hypervisors and container runtimes, firewalls, IDS/IPS, tamper-resistant MPUs and MCUs): notified body, Module B+C or H, or an EU certification scheme.
- Critical (HSMs, smart meter gateways, smartcards/secure elements): EU certification where mandated by delegated act, otherwise the Class II routes.

Classify by core functionality, not by integrated components (Implementing Regulation (EU) 2025/2392 has the technical descriptions). FOSS in Class I/II with public technical documentation may use Module A.

## Say this every time

As of late 2026 no CRA harmonised standard is cited in the Official Journal yet. EN 40000-1-1 and -1-2 were ratified on 2 November 2026 but are not expected to be cited, so they give no presumption of conformity. EN 40000-1-3 (vulnerability handling) is still a draft. Until a standard is cited, the "Class I self-assess with a standard" path is not usable in practice, so Class I effectively needs a notified body today. Check current Official Journal citations before relying on this.

## Watch for

- Self-assessment is not self-accreditation. The manufacturer self-declares.
- Self-assessment still means meeting all of Annex I, keeping the technical file 10 years, running vulnerability handling, and full liability (fines up to EUR 15M or 2.5% of turnover).

Dates: in force 10 Dec 2024, reporting from 11 Sep 2026, full application 11 Dec 2027.
