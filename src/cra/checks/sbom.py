"""Annex I Part II (1): a machine-readable SBOM is provided."""


def run(root, ctx):
    if ctx.get("sbom"):
        return []
    return ["no SBOM supplied (--sbom); cannot confirm Annex I Part II (1)"]
