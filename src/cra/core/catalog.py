"""Load the machine-readable Annex I catalog (packaged as cra/data/annex1.json)."""

import json

try:
    from importlib.resources import files  # Python 3.9+

    def _packaged():
        return files("cra").joinpath("data/annex1.json").read_text(encoding="utf-8")
except ImportError:  # Python 3.8
    import pkgutil

    def _packaged():
        return pkgutil.get_data("cra", "data/annex1.json").decode("utf-8")


def load(path=None):
    if path:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    return json.loads(_packaged())
