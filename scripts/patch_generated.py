"""Post-generation fixes for known openapi-python-client issues.

Optional JSON bodies typed ``None | Model | Unset`` are sent as-is when they are
not a model, which fails to serialize the ``UNSET`` sentinel when the body is omitted.
"""

import re
import sys
from pathlib import Path

PATTERN = re.compile(
    r'^(?P<indent> +)else:\n(?P=indent) {4}_kwargs\["json"\] = body\n', re.MULTILINE
)
REPLACEMENT = r'\g<indent>elif not isinstance(body, Unset):\n\g<indent>    _kwargs["json"] = body\n'


def patch(root: Path) -> int:
    patched = 0
    for path in root.rglob("*.py"):
        source = path.read_text()
        updated = PATTERN.sub(REPLACEMENT, source)
        if updated != source:
            if "Unset" not in source.split("def _get_kwargs")[0]:
                sys.exit(f"{path}: Unset is not imported")
            path.write_text(updated)
            patched += 1
    return patched


if __name__ == "__main__":
    count = patch(Path(sys.argv[1] if len(sys.argv) > 1 else "iamp/api"))
    sys.stdout.write(f"Patched {count} module(s)\n")
