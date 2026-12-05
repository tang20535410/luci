"""Inventory every tracked file and identify review candidates, not proven vulnerabilities."""
import collections
import json
import pathlib
import re
import subprocess

patterns = {
    "shell_execution": re.compile(r"\b(?:os\.execute|io\.popen|util\.exec|sys\.call|fs\.exec)\s*\("),
    "html_sink": re.compile(r"\b(?:innerHTML|outerHTML|insertAdjacentHTML)\b"),
    "wildcard_acl": re.compile(r'"\*"'),
}
files = subprocess.check_output(["git", "ls-files", "-z"]).decode("utf-8", "surrogateescape").split("\0")
counts = collections.Counter()
records = []
for name in filter(None, files):
    p = pathlib.Path(name)
    counts[name.split("/")[0]] += 1
    data = p.read_bytes()
    item = {"path": name, "bytes": len(data)}
    if b"\0" not in data:
        content = data.decode("utf-8", errors="replace")
        item["signals"] = {key: sum(1 for _ in rx.finditer(content)) for key, rx in patterns.items() if key != "wildcard_acl" or "/acl.d/" in name}
    records.append(item)
pathlib.Path("audit-inventory.json").write_text(json.dumps({"counts": counts, "files": records}, indent=2, ensure_ascii=True))
print("Tracked files inventoried:", len(records))
print("Static signals are review candidates; no security certification is implied.")
