#!/usr/bin/env python3
"""Check that the server registry is valid and that the docs agree with it.

Run from anywhere:

    pip install -r scripts/requirements.txt
    python scripts/validate_registry.py

Checks, in order:
  1. servers/configs/registry.yaml validates against servers/configs/schema.json
  2. every server name is unique
  3. names are alphabetically sorted inside each "# -- Section --" block
  4. the server count quoted in README.md and servers/INDEX.md equals the
     number of registry entries

Exits 0 when everything passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

REGISTRY = Path("servers/configs/registry.yaml")
SCHEMA = Path("servers/configs/schema.json")
COUNT_FILES = (Path("README.md"), Path("servers/INDEX.md"))

# "# ── AWS ─────────" style section banners in registry.yaml
SECTION_RE = re.compile(r"^#\s*─+\s*(.+?)\s*─+\s*$")
NAME_RE = re.compile(r"^- name:\s*(\S+)\s*$")
# "23 MCP servers", but not the tail of "1,862 MCP servers"
COUNT_RE = re.compile(r"(?<![\d,.])(\d+) MCP servers")

MAX_MESSAGE = 200


def check_schema(registry: object, schema: dict) -> list[str]:
    """Return one message per schema violation."""
    errors = []
    validator = Draft202012Validator(schema)
    found = sorted(
        validator.iter_errors(registry),
        key=lambda e: [str(part) for part in e.absolute_path],
    )
    for err in found:
        path = list(err.absolute_path)
        where = f"{REGISTRY.as_posix()}"
        if path and isinstance(path[0], int) and isinstance(registry, list):
            entry = registry[path[0]]
            name = entry.get("name", f"#{path[0] + 1}") if isinstance(entry, dict) else f"#{path[0] + 1}"
            where += f": entry '{name}'"
            if len(path) > 1:
                where += f", field '{path[1]}'"
        message = err.message
        if len(message) > MAX_MESSAGE:
            message = message[:MAX_MESSAGE] + "..."
        errors.append(f"{where}: {message}")
    return errors


def check_unique_names(registry: list) -> list[str]:
    """Return one message per server name used more than once."""
    seen: dict[str, int] = {}
    for entry in registry:
        if isinstance(entry, dict) and isinstance(entry.get("name"), str):
            seen[entry["name"]] = seen.get(entry["name"], 0) + 1
    return [
        f"{REGISTRY.as_posix()}: name '{name}' is used {count} times; names must be unique"
        for name, count in sorted(seen.items())
        if count > 1
    ]


def check_sorted(registry_text: str) -> list[str]:
    """Return one message per entry that breaks alphabetical order in its section."""
    errors = []
    section = "(top of file)"
    previous: str | None = None
    for lineno, line in enumerate(registry_text.splitlines(), start=1):
        banner = SECTION_RE.match(line)
        if banner:
            section = banner.group(1)
            previous = None
            continue
        entry = NAME_RE.match(line)
        if not entry:
            continue
        name = entry.group(1)
        if previous is not None and name < previous:
            errors.append(
                f"{REGISTRY.as_posix()}:{lineno}: '{name}' should come before "
                f"'{previous}' in section '{section}' "
                "(entries are kept alphabetically sorted by name)"
            )
        previous = name
    return errors


def check_counts(root: Path, total: int) -> list[str]:
    """Return one message per doc statement that disagrees with the registry size."""
    errors = []
    for relative in COUNT_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"{relative.as_posix()}: file not found")
            continue
        matches = 0
        lines = path.read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, start=1):
            for match in COUNT_RE.finditer(line):
                matches += 1
                stated = int(match.group(1))
                if stated != total:
                    errors.append(
                        f"{relative.as_posix()}:{lineno}: says {stated} MCP servers, "
                        f"but the registry has {total} entries"
                    )
        if matches == 0:
            errors.append(
                f"{relative.as_posix()}: no 'N MCP servers' statement found; "
                f"expected one saying {total} MCP servers"
            )
    return errors


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="repository root (default: the folder above scripts/)",
    )
    root = parser.parse_args().root

    try:
        registry_text = (root / REGISTRY).read_text(encoding="utf-8")
        schema = json.loads((root / SCHEMA).read_text(encoding="utf-8"))
        registry = yaml.safe_load(registry_text)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        print(f"ERROR: could not load the registry or its schema: {exc}")
        return 1

    errors = check_schema(registry, schema)
    if isinstance(registry, list):
        errors += check_unique_names(registry)
        errors += check_sorted(registry_text)
        errors += check_counts(root, len(registry))

    if errors:
        for message in errors:
            print(f"ERROR: {message}")
        print(f"FAILED: {len(errors)} problem(s) found")
        return 1

    print(
        f"OK: {len(registry)} servers - schema valid, names unique, "
        "sections sorted, counts match"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
