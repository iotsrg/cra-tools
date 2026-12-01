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
- Important Class I (password managers, VPNs, browsers, routers, antivirus, access control, boot managers): Module A only if a harmonised standard is fully applied, otherwise a notified body.
- Important Class II (firewalls, IDS/IPS, hypervisors, tamper-resistant MCUs, industrial routers): notified body, Module B+C or H.
- Critical (HSMs, smart meter gateways, secure elements): notified body, and possibly mandatory EUCC.

## Say this every time

As of late 2026 no CRA harmonised standard is cited in the Official Journal yet. EN 40000-1-1 and -1-2 reached formal approval around October 2026 (ratification scheduled 2 November 2026); EN 40000-1-3 (vulnerability handling) is still a draft. Until a standard is cited, the "Class I self-assess with a standard" path is not usable in practice, so Class I effectively needs a notified body today. Check current Official Journal citations before relying on this.

## Watch for

- Self-assessment is not self-accreditation. The manufacturer self-declares.
- Self-assessment still means meeting all of Annex I, keeping the technical file 10 years, running vulnerability handling, and full liability (fines up to EUR 15M or 2.5% of turnover).

Dates: in force 10 Dec 2024, reporting from 11 Sep 2026, full application 11 Dec 2027.
