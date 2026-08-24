"""Check registry. Each check(root, ctx) returns a list of evidence strings.
An empty list means PASS.
"""

from . import hardening, secrets, accounts, services, sbom

REGISTRY = {
    "elf-hardening": hardening.run,
    "secrets": secrets.run,
    "default-accounts": accounts.run,
    "insecure-services": services.run,
    "sbom-present": sbom.run,
}
