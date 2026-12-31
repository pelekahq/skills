#!/usr/bin/env python3
"""Check every skill against Anthropic's skill rules and Peleka's copy rules; --zip packages them.

Usage: python3 scripts/check.py [--zip]
"""
import os
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Anthropic's limits for the frontmatter fields
NAME_MAX = 64
DESCRIPTION_MAX = 1024
# Anthropic suggests keeping SKILL.md under 500 lines; Peleka's are meant to be far shorter
BODY_MAX_LINES = 200
RESERVED = ("anthropic", "claude")
# Peleka copy rules: words never used in anything a customer reads
BANNED = [
    (r"\bcampaigns?\b", 'say "broadcast"'),
    (r"\bjourneys?\b", 'say "automation"'),
    (r"\bchurch(es)?\b|\bmosques?\b|\bcharit(y|ies)\b", 'say "nonprofits"'),
    (r"\bsign(ed)? in\b", 'say "log in"'),
]
# Every tool a skill names must exist on the Peleka MCP server. Peleka's team runs this with the
# backend checked out next to this repo (or PELEKA_MCP_SERVICE set); elsewhere the check is skipped.
MCP_SERVICE = Path(os.environ.get("PELEKA_MCP_SERVICE", ROOT.parent / "backend/src/modules/mcp/peleka-mcp.service.ts"))


def skill_dirs():
    return sorted(p for p in (ROOT / "skills").iterdir() if (p / "SKILL.md").is_file())


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return None, text
    fields = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) > 1 and value[0] == value[-1] == '"':
            value = value[1:-1].replace('\\"', '"')
        elif ": " in value or " #" in value or value[:1] in "\"'{[&*!|>%@`":
            # Strict YAML parsers (the skills installer, other AI tools) reject this unquoted
            value = None
        fields[key.strip()] = value
    return fields, m.group(2)


def known_tools():
    if not MCP_SERVICE.is_file():
        return None
    return set(re.findall(r"'(peleka_[a-z_]+)',", MCP_SERVICE.read_text()))


def check(skill, tools):
    problems = []
    text = (skill / "SKILL.md").read_text()
    fields, body = frontmatter(text)
    if fields is None:
        return ["SKILL.md has no frontmatter between --- lines"]
    for key, value in fields.items():
        if value is None:
            return [f'{key}: put the value in double quotes (it has ": " or another character strict YAML refuses)']
    name, desc = fields.get("name", ""), fields.get("description", "")
    if not re.fullmatch(r"[a-z0-9-]{1,%d}" % NAME_MAX, name):
        problems.append(f"name {name!r}: lowercase letters, numbers and hyphens, up to {NAME_MAX}")
    if any(w in name for w in RESERVED):
        problems.append(f"name {name!r} uses a reserved word")
    if name != skill.name:
        problems.append(f"name {name!r} doesn't match the folder {skill.name!r}")
    if not desc or len(desc) > DESCRIPTION_MAX:
        problems.append(f"description is {len(desc)} characters (1 to {DESCRIPTION_MAX})")
    if re.search(r"<[a-zA-Z/]", name + desc):
        problems.append("name or description contains an XML tag")
    if "Use when" not in desc:
        problems.append('description should say when to use it ("Use when …")')
    lines = body.count("\n")
    if lines > BODY_MAX_LINES:
        problems.append(f"SKILL.md body is {lines} lines (keep under {BODY_MAX_LINES})")

    for md in skill.rglob("*.md"):
        content = md.read_text()
        rel = md.relative_to(ROOT)
        for pattern, fix in BANNED:
            for m in re.finditer(pattern, content, re.I):
                problems.append(f"{rel}: '{m.group(0)}', {fix}")
        if "—" in content:
            problems.append(f"{rel}: em dash; use a comma, colon or full stop")
        for link in re.findall(r"\]\(([^)#:]+\.md)\)", content):
            if not (md.parent / link).is_file():
                problems.append(f"{rel}: links to missing {link}")
        if tools is not None:
            for tool in set(re.findall(r"\bpeleka_[a-z_]+\b", content)):
                if tool not in tools:
                    problems.append(f"{rel}: tool {tool} doesn't exist on the MCP server")
    return problems


def package(skill):
    out = ROOT / "dist" / f"{skill.name}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(skill.rglob("*")):
            if f.is_file() and not f.name.startswith("."):
                z.write(f, f"{skill.name}/{f.relative_to(skill)}")
    return out


def main():
    tools = known_tools()
    if tools is None:
        print("note: backend not found next to this folder, tool names not checked")
    failed = False
    for skill in skill_dirs():
        problems = check(skill, tools)
        if problems:
            failed = True
            print(f"✗ {skill.name}")
            for p in problems:
                print(f"    {p}")
        else:
            print(f"✓ {skill.name}")
    if failed:
        sys.exit(1)
    if "--zip" in sys.argv:
        for skill in skill_dirs():
            print(f"  packaged {package(skill).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
