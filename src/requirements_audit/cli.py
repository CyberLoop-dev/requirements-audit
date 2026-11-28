from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

from packaging.requirements import InvalidRequirement, Requirement
from packaging.utils import canonicalize_name


def audit(path: Path) -> dict[str, Any]:
    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    invalid: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    unpinned: list[dict[str, Any]] = []
    for line_no, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("-"):
            skipped.append({"line": line_no, "value": line, "reason": "pip option or include directive is not expanded"})
            continue
        line = re.sub(r"\s+#.*$", "", line).strip()
        try:
            requirement = Requirement(line)
        except InvalidRequirement as exc:
            invalid.append({"line": line_no, "value": line, "error": str(exc)})
            continue
        name = canonicalize_name(requirement.name)
        specifier = str(requirement.specifier)
        pinned = bool(specifier) and all(
            item.operator in {"==", "==="} and "*" not in item.version
            for item in requirement.specifier
        )
        record = {"line": line_no, "requirement": str(requirement), "specifier": specifier,
                  "extras": sorted(requirement.extras), "marker": str(requirement.marker or ""),
                  "direct_url": bool(requirement.url), "pinned": pinned}
        groups[name].append(record)
        if not pinned and not requirement.url:
            unpinned.append({"name": name, "line": line_no, "requirement": str(requirement)})
    duplicates = []
    for name, entries in sorted(groups.items()):
        if len(entries) > 1:
            specs = sorted({entry["specifier"] for entry in entries})
            duplicates.append({"name": name, "lines": [entry["line"] for entry in entries],
                               "requirements": [entry["requirement"] for entry in entries],
                               "different_specifiers": len(specs) > 1})
    return {"file": str(path), "requirement_count": sum(map(len, groups.values())),
            "unique_package_count": len(groups), "duplicate_names": duplicates,
            "unpinned": unpinned, "invalid": invalid, "skipped_options": skipped,
            "note": "This is a static file audit; it does not resolve dependencies or expand -r include files."}


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a requirements file without installing packages.")
    parser.add_argument("file", type=Path, help="requirements.txt path")
    parser.add_argument("--strict-unpinned", action="store_true", help="Exit 1 for duplicates or unpinned entries")
    args = parser.parse_args()
    try:
        result = audit(args.file)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    if result["invalid"]:
        return 2
    if args.strict_unpinned and (result["duplicate_names"] or result["unpinned"]):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
