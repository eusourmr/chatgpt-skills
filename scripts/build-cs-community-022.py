#!/usr/bin/env python3
"""Build portable public downloads; do not publish the account-bound Web package."""
import hashlib
import json
import re
import stat
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins/cs-navigator-community-022"
OUT = ROOT / "dist/community-0.22.0"
VERSION = "0.22.0"
NAME = "cs-navigator-community"
SKILLS = {"cs-navigator-community", "academic-writing-labs", "document-compliance-labs", "engineering-investigator-labs", "text-integrity-labs", "ux-quality-gate-labs"}

def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def source_files():
    entries = {}
    for p in sorted(SOURCE.rglob("*")):
        if p.is_symlink():
            raise ValueError("Symlink forbidden")
        if p.is_file():
            name = p.relative_to(SOURCE).as_posix()
            if p.name in (".app.json", "mcp.json", ".mcp.json") or name.startswith(("hooks/", "scripts/")):
                raise ValueError("Private app or MCP binding forbidden")
            entries[name] = p.read_bytes()
    entries["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    for p, data in entries.items():
        if re.search(rb"(asdk_app_[0-9a-f]{16,}|pluginrel_[0-9a-f]{16,}|plugins_[0-9a-f]{16,})", data):
            raise ValueError("Account-specific identifier: " + p)
    for p in ("plugin.json", ".codex-plugin/plugin.json"):
        m = json.loads(entries[p])
        assert m["name"] == NAME and m["version"] == VERSION
        assert not any(k in m for k in ("apps", "mcpServers", "mcp"))
        assert "apps" not in m.get("extensions", {}).get("com.openai", {})
    root = json.loads(entries["plugin.json"])
    overlay = json.loads(entries[".codex-plugin/plugin.json"])
    ext = root["extensions"]["com.openai"]
    interface = ext["interface"]
    assert 0 < len(interface["displayName"]) <= 30
    assert 0 < len(interface["shortDescription"]) <= 30
    assert 0 < len(interface["longDescription"]) <= 4000
    assert 0 < len(interface["developerName"]) <= 80
    assert interface["category"] == "Productivity"
    prompts = interface["defaultPrompt"]
    assert 1 <= len(prompts) <= 3 and len(set(prompts)) == len(prompts)
    assert all(0 < len(p) <= 128 and len(p.splitlines()) == 1 and "@" not in p for p in prompts)
    for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        assert interface[key].startswith("https://github.com/eusourmr/chatgpt-skills")
    for key in ("logo", "composerIcon"):
        path = interface[key].removeprefix("./")
        data = entries[path]
        assert data[:8] == bytes.fromhex("89504e470d0a1a0a") and len(data) <= 5 * 1024 * 1024
        width, height = (int.from_bytes(data[o:o+4], "big") for o in (16,20))
        assert width == height and width >= (256 if key == "logo" else 48)
        # Check PNG chunks and decompress scanlines, not just the header.
        import zlib
        pos, compressed = 8, bytearray()
        while pos < len(data):
            n = int.from_bytes(data[pos:pos+4], "big")
            kind = data[pos+4:pos+8]
            body = data[pos+8:pos+8+n]
            assert pos + 12 + n <= len(data)
            assert zlib.crc32(kind + body) == int.from_bytes(data[pos+8+n:pos+12+n], "big")
            if kind == b"IDAT": compressed.extend(body)
            pos += n + 12
            if kind == b"IEND": break
        assert kind == b"IEND" and pos == len(data)
        decoded = zlib.decompress(compressed)
        assert data[24:29] == bytes([2,3,0,0,0])
        assert len(decoded) == height * (1 + (width * 2 + 7)//8)
    assert ext["onboardingSkill"].removeprefix("./") in entries
    assert b"CS-ON-01" in entries[ext["onboardingSkill"].removeprefix("./")]
    assert all(overlay["interface"].get(k) == v for k,v in interface.items())
    assert overlay["extensions"]["com.openai"]["onboardingSkill"] == ext["onboardingSkill"]
    assert ext["publication"]["countries"] == []
    assert len(ext["publication"]["translations"]["pt-BR"]["subtitle"]) <= 30
    assert not ext.get("requires_local_executor", False)
    dirs = {p.split("/")[1] for p in entries if p.endswith("/SKILL.md")}
    assert dirs == SKILLS
    for n in SKILLS:
        p = f"skills/{n}/SKILL.md"
        assert re.search(rb"^name: " + n.encode() + rb"$", entries[p], re.M)
        assert len(NAME + ":" + n) <= 64
        assert b"CS-SQ-01" in entries[p] and b"CS-HUM-01" in entries[p]
    assert sum(b"CS-WEB-01" in entries[f"skills/{n}/SKILL.md"] for n in SKILLS) == 4
    q = json.loads(entries["QUALIFICATION-MANIFEST.json"])
    assert q["candidate_host_accepted"] is False and q["public_directory_approved"] is False
    q["files"] = {p: sha(b) for p,b in entries.items() if p.startswith("skills/")}
    entries["QUALIFICATION-MANIFEST.json"] = encode(q)
    return entries

def archive(path, entries):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p, data in sorted(entries.items()):
            info = zipfile.ZipInfo(p, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (stat.S_IFREG | 0o644) << 16
            z.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None and set(z.namelist()) == set(entries)
        assert all(z.read(p) == b for p,b in entries.items())
    return sha(path.read_bytes())

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    entries = source_files()
    assets = {}
    name = f"cs-navigator-community-{VERSION}.zip"
    assets[name] = archive(OUT / name, entries)
    for skill in sorted(SKILLS):
        prefix = f"skills/{skill}/"
        files = {p[len(prefix):]: b for p,b in entries.items() if p.startswith(prefix)}
        files["LICENSE"] = entries["LICENSE"]
        for notice in ("NOTICE-HUMANIZER.md", "NOTICE-UX-SOURCES.md"):
            files[notice] = entries[notice]
        assert "SKILL.md" in files
        name = f"{skill}-skill-{VERSION}.zip"
        assets[name] = archive(OUT / name, files)
    # Stable filenames enable one-click download links across future releases.
    for alias, original in {"cs-navigator-community.zip": f"cs-navigator-community-{VERSION}.zip", "cs-navigator-skill.zip": f"cs-navigator-community-skill-{VERSION}.zip"}.items():
        (OUT / alias).write_bytes((OUT / original).read_bytes())
        assets[alias] = sha((OUT / alias).read_bytes())
        assert assets[alias] == assets[original]
    (OUT / "SHA256SUMS.txt").write_text("".join(f"{h}  {n}\n" for n,h in sorted(assets.items())), encoding="utf-8")
    print(json.dumps({"version":VERSION,"skills":len(SKILLS),"zip_assets":len(assets),"host_qualified":False,"assets":assets},sort_keys=True))

if __name__ == "__main__":
    build()
