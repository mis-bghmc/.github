#!/usr/bin/env python3
"""Conservative scanner for risky database commands and code snippets."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


BLOCK_PATTERNS = [
    (r"\bphp\s+artisan\s+migrate:(fresh|refresh|reset|rollback)\b", "destructive Laravel migration command"),
    (r"\bphp\s+artisan\s+db:wipe\b", "database wipe command"),
    (r"\bphp\s+artisan\b[^\n]*\s--force\b", "forced artisan database-capable command"),
    (r"\b(drop|truncate|alter|rename)\s+(table|database|schema|column|index)\b", "destructive schema SQL"),
    (r"\bdelete\s+from\s+[\w.\[\]`\"]+\s*(;|$)", "DELETE without visible WHERE"),
    (r"\bupdate\s+[\w.\[\]`\"]+\s+set\b(?:(?!\bwhere\b).)*(;|$)", "UPDATE without visible WHERE"),
    (r"::query\(\)\s*->\s*(delete|forceDelete|update)\s*\(", "unscoped Eloquent write"),
    (r"DB::table\([^)]+\)\s*->\s*(delete|truncate|update)\s*\(", "possibly unscoped query builder write"),
    (r"Schema::drop(IfExists)?\s*\(", "schema drop in migration"),
    (r"DB::statement\([^)]*(drop|truncate|alter|delete|update)\b", "raw destructive SQL statement"),
]

WARN_PATTERNS = [
    (r"\bphp\s+artisan\s+migrate\b", "Laravel migration execution"),
    (r"\bphp\s+artisan\s+db:seed\b", "database seeding"),
    (r"\b(create|insert\s+into|merge|replace)\b", "database insert/create operation"),
    (r"\b(delete|update)\b", "database write keyword"),
    (r"->\s*(delete|forceDelete|update|insert|upsert|increment|decrement|restore)\s*\(", "Eloquent/query builder write"),
    (r"Schema::(create|table|rename)\s*\(", "schema-changing migration"),
    (r"\b(chunk|chunkById|cursor)\s*\(", "bulk iteration may write many rows"),
]


def scan_text(text: str) -> list[tuple[str, str]]:
    findings: list[tuple[str, str]] = []
    for pattern, reason in BLOCK_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL):
            findings.append(("block", reason))
    for pattern, reason in WARN_PATTERNS:
        if re.search(pattern, text, flags=re.IGNORECASE | re.DOTALL):
            findings.append(("warn", reason))
    return findings


def read_inputs(paths: list[str], text: str | None) -> list[tuple[str, str]]:
    inputs: list[tuple[str, str]] = []
    if text:
        inputs.append(("<text>", text))
    for raw_path in paths:
        path = Path(raw_path)
        try:
            inputs.append((str(path), path.read_text(encoding="utf-8", errors="replace")))
        except OSError as exc:
            inputs.append((str(path), f"READ_ERROR: {exc}"))
    return inputs


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan commands/files for database safety risks.")
    parser.add_argument("paths", nargs="*", help="Files to scan")
    parser.add_argument("--text", help="Command or snippet to scan")
    args = parser.parse_args()

    inputs = read_inputs(args.paths, args.text)
    if not inputs:
        parser.error("provide --text or at least one file path")

    exit_code = 0
    for label, content in inputs:
        findings = scan_text(content)
        if any(level == "block" for level, _ in findings):
            exit_code = 2
        elif findings and exit_code == 0:
            exit_code = 1

        if not findings:
            print(f"{label}: ok")
            continue

        print(f"{label}:")
        seen = set()
        for level, reason in findings:
            key = (level, reason)
            if key in seen:
                continue
            seen.add(key)
            print(f"  {level}: {reason}")

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
