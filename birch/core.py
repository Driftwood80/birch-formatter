import json
from typing import Any


def format_json(raw: str, indent: int = 2) -> str:
    """Return a pretty-printed, key-sorted version of a JSON string."""
    return json.dumps(json.loads(raw), indent=indent, sort_keys=True)


def extract(raw: str, path: str) -> Any:
    """Extract a dotted key path from a JSON string (e.g. 'a.b.0.c')."""
    data = json.loads(raw)
    for part in path.split("."):
        if isinstance(data, list):
            data = data[int(part)]
        else:
            data = data[part]
    return data
