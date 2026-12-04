#!/usr/bin/env python3
"""Create isolated beta.10 from verified beta.9; never edit canonical source."""
import argparse
import hashlib
import importlib.util
import json
import stat
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VERSION = "0.20.0-beta.10"
BASE = "0.20.0-beta.9"
APP = ".app.json"
OVERLAY = HERE / "overlay"
SPECIALISTS = {"cs-navigator-labs", "engineering-investigator-labs",
               "ux-quality-gate-labs", "text-integrity-labs"}
INDEX = "skills/cs-navigator-labs/references/MODERN_WEB_GUIDANCE_INDEX.json"
EXPECTED = {f"skills/{name}/SKILL.md" for name in SPECIALISTS} | {INDEX}

def canonical():
    spec = importlib.util.spec_from_file_location(
        "canonical_builder", ROOT / "scripts/build-cs-web-labs-current.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()

def candidate():
    module = canonical()
    before = module.source_files()
    if module.validate(before) != BASE:
        raise ValueError("Candidate requires canonical beta.9")
    entries = dict(before)
    changed = {}
    for p in sorted(OVERLAY.rglob("*")):
        if p.is_symlink():
            raise ValueError("Overlay symlink forbidden")
        if p.is_file():
            changed[p.relative_to(OVERLAY).as_posix()] = p.read_bytes()
    if set(changed) != EXPECTED:
        raise ValueError("Unexpected overlay file list")
    for p, data in changed.items():
        if p.endswith("SKILL.md"):
            original = before[p].decode().rstrip()
            if p.startswith("skills/cs-navigator-labs/"):
                original = original.replace(
                    "version `0.20.0-beta.9`", "version `0.20.0-beta.10` (candidate)", 1)
            if not data.decode().startswith(original + "\n\n## CS-WEB-01"):
                raise ValueError("Existing skill contract changed: " + p)
    index = json.loads(changed[INDEX])
    guides = index["guides"]
    if (index["revision"] != "9eb7c2884b645e85d6da1731fcaa96f5146f01a6"
        or index["license"] != "Apache-2.0"
        or len(guides) != 237
        or len({g["path"] for g in guides}) != len(guides)
        or len(index["sampled_guides"]) != 16
        or not set(index["sampled_guides"]).issubset({g["path"] for g in guides})
        or any(len(g["blob_sha"]) != 40 or any(c not in "0123456789abcdef" for c in g["blob_sha"])
               for g in guides)):
        raise ValueError("Source index invalid")
    entries.update(changed)
    for p in ("plugin.json", ".codex-plugin/plugin.json"):
        meta = json.loads(entries[p])
        meta["version"] = VERSION
        entries[p] = encode(meta)
    quality = json.loads(entries["QUALIFICATION-MANIFEST.json"])
    quality.update(version=VERSION, candidate_host_accepted=False,
                   native_host_invocation_tested=False,
                   modern_web_guidance_state="source_sampled_not_host_behavior_validated",
                   modern_web_guidance_revision=index["revision"],
                   modern_web_guidance_host_cases_executed=0,
                   modern_web_guidance_guide_count=len(guides),
                   modern_web_guidance_sampled_guides=16,
                   source_intent="CS-SQ-01 preserved; four web profiles extended with CS-WEB-01")
    quality["files"] = {p: hashlib.sha256(v).hexdigest()
                        for p, v in sorted(entries.items()) if p.startswith("skills/")}
    entries["QUALIFICATION-MANIFEST.json"] = encode(quality)
    entries["README.md"] = (
        "# Candidate beta.10 — CS-WEB-01\n\n"
        "Isolated source candidate; not installed or host-qualified. "
        "The following beta.9 README is historical baseline documentation.\n\n"
    ).encode() + before["README.md"]
    if entries[APP] != before[APP] or any(
        entries[p] != before[p] for p in before
        if p not in EXPECTED | {"plugin.json", ".codex-plugin/plugin.json",
                                "QUALIFICATION-MANIFEST.json", "README.md"}):
        raise ValueError("Unexpected baseline mutation")
    if module.validate(entries) != VERSION:
        raise ValueError("Candidate validation failed")
    return entries

def build(output):
    entries = candidate()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path, data in sorted(entries.items()):
            info = zipfile.ZipInfo("cs-navigator-web-labs/" + path, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_name(output.name + ".sha256").write_text(
        f"{digest}  {output.name}\n", encoding="utf-8")
    return {"version": VERSION, "files": len(entries), "sha256": digest,
            "host_qualified": False, "installed": False}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=ROOT / "dist" / "cs-navigator-web-labs-0.20.0-beta.10-candidate.zip")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        print(json.dumps({"version": VERSION, "files": len(candidate()),
                          "host_qualified": False, "installed": False}))
    else:
        print(json.dumps(build(args.output), sort_keys=True))
