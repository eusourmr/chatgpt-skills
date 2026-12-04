#!/usr/bin/env python3
"""Build the private Web 0.21.0 stable-version track; no account mutation."""
import argparse
import hashlib
import json
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins/cs-navigator-web-stable"
BASE = ROOT / "plugins/cs-navigator-web-labs-current"
VERSION = "0.21.0"
NAME = "cs-navigator-web-labs"

def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()

def source_files():
    entries = {}
    for p in sorted(SOURCE.rglob("*")):
        if p.is_symlink():
            raise ValueError("Symlink forbidden")
        if p.is_file():
            entries[p.relative_to(SOURCE).as_posix()] = p.read_bytes()
    for p in ("plugin.json", ".codex-plugin/plugin.json"):
        a, b = json.loads(entries[p]), json.loads((BASE / p).read_bytes())
        if a["version"] != VERSION or a["name"] != NAME:
            raise ValueError("Identity/version mismatch")
        for k in b:
            if k not in ("version", "keywords") and a.get(k) != b[k]:
                raise ValueError("Unexpected metadata change: " + k)
    if entries[".app.json"] != (BASE / ".app.json").read_bytes():
        raise ValueError("Registry binding changed")
    if any(p.rsplit("/", 1)[-1] in ("mcp.json", ".mcp.json") for p in entries):
        raise ValueError("Portable MCP forbidden")
    skills = [p for p in entries if p.endswith("/SKILL.md")]
    expected = {p.relative_to(BASE).as_posix() for p in BASE.rglob("SKILL.md")}
    if set(skills) != expected or len(skills) != 6:
        raise ValueError("Six existing Skills required")
    for p in skills:
        if b"CS-SQ-01" not in entries[p] or b"CS-HUM-01" not in entries[p]:
            raise ValueError("Missing semantic/natural profile: " + p)
    web = [p for p in skills if b"CS-WEB-01" in entries[p]]
    if len(web) != 4:
        raise ValueError("Four Web profiles required")
    index = json.loads(entries["skills/cs-navigator-labs/references/MODERN_WEB_GUIDANCE_INDEX.json"])
    if len(index["guides"]) != 237 or len({g["path"] for g in index["guides"]}) != 237:
        raise ValueError("Source index drift")
    q = json.loads(entries["QUALIFICATION-MANIFEST.json"])
    if (q["version"] != VERSION or q["plugin_name"] != NAME or
        q["candidate_host_accepted"] is not False or
        q["humanizer_host_cases_executed"] != 0 or
        q["modern_web_guidance_host_cases_executed"] != 0 or
        q["umnoo_integration"] != "disabled_not_integrated"):
        raise ValueError("Unqualified promotion or integration")
    q["files"] = {p: hashlib.sha256(v).hexdigest() for p, v in sorted(entries.items()) if p.startswith("skills/")}
    entries["QUALIFICATION-MANIFEST.json"] = encode(q)
    return entries

def build(output):
    entries = source_files()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path, data in sorted(entries.items()):
            info = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(output) as z:
        if z.testzip() or set(z.namelist()) != set(entries):
            raise ValueError("Archive integrity")
        q = json.loads(z.read("QUALIFICATION-MANIFEST.json"))
        for p, h in q["files"].items():
            if hashlib.sha256(z.read(p)).hexdigest() != h:
                raise ValueError("Manifest mismatch")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="utf-8")
    return {"version": VERSION, "files": len(entries), "sha256": digest, "host_qualified": False}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--output", type=Path, default=ROOT / "dist/cs-navigator-web-0.21.0.zip")
    args = p.parse_args()
    print(json.dumps(build(args.output), sort_keys=True))
