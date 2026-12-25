#!/usr/bin/env python3
"""Checks skills, manifests, and pins. Standard library only."""
import json, re, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
errors = []

market = json.loads((root / ".claude-plugin/marketplace.json").read_text())
listed = {p["name"] for p in market["plugins"]}

for p in market["plugins"]:
    if isinstance(p["source"], dict) and not re.fullmatch(r"[0-9a-f]{40}", p["source"].get("sha", "")):
        errors.append(f"marketplace: {p['name']} needs a full 40-character sha")
deps = [d for p in market["plugins"] for d in p.get("dependencies", [])]
for d in deps:
    name = d if isinstance(d, str) else d["name"]
    if name not in listed:
        errors.append(f"marketplace: dependency {name} is not in marketplace.json")

router = (root / "skills/engineer/SKILL.md").read_text()
skills = sorted((root / "skills").iterdir())
for folder in skills:
    file = folder / "SKILL.md"
    if not file.is_file():
        errors.append(f"{folder.name}: SKILL.md is missing")
        continue
    text = file.read_text()
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    meta = dict(re.findall(r"^([\w-]+): (.+)$", front.group(1), re.M)) if front else {}
    if meta.get("name") != folder.name:
        errors.append(f"{folder.name}: name must match the folder")
    if not 40 <= len(meta.get("description", "")) <= 1024:
        errors.append(f"{folder.name}: description must be 40 to 1024 characters")
    for link in re.findall(r"\]\((?!https?:)([^)#]+)\)", text):
        if not (folder / link).is_file():
            errors.append(f"{folder.name}: broken link {link}")
    if len(text.splitlines()) > 150:
        errors.append(f"{folder.name}: over 150 lines")
    if folder.name != "engineer" and f"`{folder.name}`" not in router:
        errors.append(f"{folder.name}: missing from the routing table in engineer")

print("\n".join(errors) or f"OK: {len(skills)} skills, {len(listed)} plugins")
sys.exit(bool(errors))
