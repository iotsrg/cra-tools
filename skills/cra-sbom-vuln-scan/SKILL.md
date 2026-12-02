---
name: cra-sbom-vuln-scan
description: Check an SBOM's components against known vulnerabilities for CRA Annex I Part I (2)(a), "no known exploitable vulnerabilities at ship time". Use when someone has a product, container, or firmware and wants a component-level CRA vulnerability gate.
license: CC0-1.0
---

# CRA SBOM Vulnerability Scan

Gate a product against Annex I Part I (2)(a). Output: which shipped component, at which version, has which known vulnerability.

## Run

1. No SBOM yet: `syft <target> -o cyclonedx-json > sbom.json`.
2. Scan it. Use an existing scanner, do not reinvent one:
   - `grype sbom:sbom.json`, or OSV-Scanner, or shieldbom.
   - Minimal OSV check: POST package URLs to https://api.osv.dev/v1/querybatch. If a purl already has @version, do not also send a version field; OSV rejects that.
3. Any component with a known vuln is a Part I (2)(a) candidate.

## Rules

- OSV "known vuln" is not the same as CRA "known exploitable". Flag candidates; confirm reachability before calling it a breach.
- No purl means no reliable lookup. Report those as skipped, do not guess.
- No findings is not proof of none. Note the database's coverage limits.

## Output

PASS/FAIL for Part I (2)(a), a table of component@version and vuln IDs, and optional SARIF plus a non-zero exit for CI.
