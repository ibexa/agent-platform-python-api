"""Download the Ibexa Agent Platform OpenAPI spec and keep only `public` operations.

Usage: python scripts/prepare_openapi.py [--source URL_OR_PATH] [--output PATH]
"""

import argparse
import json
import sys
import urllib.request
from pathlib import Path
from typing import Any

DEFAULT_SOURCE = "https://api.ibexa.ai/api/v1/openapi.json"
DEFAULT_OUTPUT = Path(__file__).resolve().parent.parent / "spec" / "openapi.public.json"
PUBLIC_TAG = "public"
HTTP_METHODS = {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
COMPONENT_PREFIX = "#/components/"


def load(source: str) -> dict[str, Any]:
    if source.startswith(("http://", "https://")):
        with urllib.request.urlopen(source, timeout=60) as response:  # noqa: S310
            return json.load(response)
    return json.loads(Path(source).read_text())


def filter_public(spec: dict[str, Any]) -> dict[str, Any]:
    paths: dict[str, Any] = {}
    for path, item in spec.get("paths", {}).items():
        kept = {
            key: value
            for key, value in item.items()
            if key not in HTTP_METHODS or PUBLIC_TAG in value.get("tags", [])
        }
        if any(key in HTTP_METHODS for key in kept):
            paths[path] = kept

    result = {**spec, "paths": paths}
    result["tags"] = [t for t in spec.get("tags", []) if t.get("name") == PUBLIC_TAG]
    result["components"] = prune_components(spec.get("components", {}), paths)
    strip_tag_prefixes(result["paths"])
    drop_freeform_titles(result["paths"])
    drop_freeform_titles(result["components"])
    # Distinct component names can share a title, which collides in the generator.
    for name, schema in result["components"].get("schemas", {}).items():
        if "title" in schema:
            schema["title"] = name
    return result


def strip_tag_prefixes(paths: dict[str, Any]) -> None:
    """Turn `executions-create_execution` into `create_execution`; the tag is already the module package."""
    seen: set[tuple[str, str]] = set()
    for item in paths.values():
        for key, operation in item.items():
            if key not in HTTP_METHODS:
                continue
            tag = next((t for t in operation.get("tags", []) if t != PUBLIC_TAG), None)
            operation_id = operation.get("operationId", "")
            if tag and operation_id.startswith(f"{tag}-"):
                operation_id = operation_id.removeprefix(f"{tag}-")
                operation["operationId"] = operation_id
            if (tag or "", operation_id) in seen:
                raise ValueError(
                    f"Duplicate operationId '{operation_id}' in tag '{tag}'"
                )
            seen.add((tag or "", operation_id))


def drop_freeform_titles(node: Any) -> None:
    """Free-form objects with colliding titles (e.g. "Config") make the generator fail; plain dicts suffice."""
    if isinstance(node, dict):
        if node.get("type") == "object" and "properties" not in node:
            node.pop("title", None)
        for value in node.values():
            drop_freeform_titles(value)
    elif isinstance(node, list):
        for value in node:
            drop_freeform_titles(value)


def collect_refs(node: Any, refs: set[str]) -> None:
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith(COMPONENT_PREFIX):
            refs.add(ref)
        for value in node.values():
            collect_refs(value, refs)
    elif isinstance(node, list):
        for value in node:
            collect_refs(value, refs)


def prune_components(
    components: dict[str, Any], paths: dict[str, Any]
) -> dict[str, Any]:
    """Keep only components reachable from the remaining paths (security schemes are kept)."""
    needed: set[str] = set()
    collect_refs(paths, needed)

    pending = list(needed)
    while pending:
        section, name = pending.pop().removeprefix(COMPONENT_PREFIX).split("/", 1)
        target = components.get(section, {}).get(name)
        if target is None:
            continue
        found: set[str] = set()
        collect_refs(target, found)
        pending.extend(found - needed)
        needed |= found

    pruned: dict[str, Any] = {}
    for section, entries in components.items():
        if section == "securitySchemes":
            pruned[section] = entries
            continue
        kept = {
            name: value
            for name, value in entries.items()
            if f"{COMPONENT_PREFIX}{section}/{name}" in needed
        }
        if kept:
            pruned[section] = kept
    return pruned


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    filtered = filter_public(load(args.source))
    if not filtered["paths"]:
        sys.stderr.write(
            f"No operations tagged '{PUBLIC_TAG}' found in {args.source}\n"
        )
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(filtered, indent=2, ensure_ascii=False) + "\n")
    sys.stdout.write(f"Wrote {len(filtered['paths'])} public paths to {args.output}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
