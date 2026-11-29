"""Deterministic analysis of added lines in unified Git text diffs."""
import re
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str
    severity: str
    message: str

RULES = (
    ("dynamic-execution", "high", re.compile(r"\b(?:eval|exec)\s*\("), "Review dynamic code execution."),
    ("shell-execution", "high", re.compile(r"\bshell\s*=\s*True\b"), "Review shell injection exposure."),
    ("disabled-tls", "high", re.compile(r"\bverify\s*=\s*False\b"), "TLS verification appears disabled."),
    ("bare-except", "medium", re.compile(r"^\s*except\s*:"), "Catch specific exceptions."),
    ("debug-output", "low", re.compile(r"^\s*print\s*\("), "Review whether debug output belongs in production."),
)

def analyze(diff: str) -> dict:
    path = ""
    line = None
    added = removed = 0
    files = set()
    findings = []
    for raw in diff.splitlines():
        if raw.startswith("diff --git "):
            path = ""
            line = None
        elif line is None and raw.startswith("+++ "):
            path = raw[4:].removeprefix("b/")
            if path != "/dev/null":
                files.add(path)
        elif raw.startswith("@@ "):
            match = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", raw)
            line = int(match.group(1)) if match else None
        elif line is not None:
            if raw.startswith("+"):
                added += 1
                for rule, severity, pattern, message in RULES:
                    if pattern.search(raw[1:]):
                        findings.append(Finding(path, line, rule, severity, message))
                line += 1
            elif raw.startswith("-"):
                removed += 1
            elif raw.startswith(" "):
                line += 1
    return {"files": sorted(files), "added": added, "removed": removed,
            "findings": [asdict(f) for f in findings]}
