#!/usr/bin/env python3
"""Build skills.json: a machine-readable index of every skill in this repo.

Agents fetch it from
https://raw.githubusercontent.com/devops-team-epicenter/joejuarez-skills/main/skills.json
to see whether a newer version of a skill exists, or a skill they don't have yet.

Run after changing any SKILL.md:  python3 scripts/build_index.py
scripts/validate.py fails if skills.json is out of date.
Version, updated date and min_connector come from each skill's frontmatter `metadata`.
"""
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/devops-team-epicenter/joejuarez-skills/main"


def build():
    skills = []
    for skill_md in sorted(ROOT.glob("*/SKILL.md")):
        text = skill_md.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        fm = yaml.safe_load(m.group(1)) if m else {}
        meta = fm.get("metadata") or {}
        folder = skill_md.parent.name
        entry = {
            "name": fm.get("name", folder),
            "version": str(meta.get("version", "1.0.0")),
            "updated": str(meta.get("updated", "")),
            "description": " ".join(str(fm.get("description", "")).split()),
            "path": folder,
            "skill_url": f"{RAW}/{folder}/SKILL.md",
        }
        if meta.get("min_connector"):
            entry["min_connector"] = str(meta["min_connector"])
        refs = sorted(p.relative_to(ROOT).as_posix() for p in (skill_md.parent / "references").glob("*.md"))
        if refs:
            entry["references"] = [f"{RAW}/{r}" for r in refs]
        skills.append(entry)
    return {"repo": "devops-team-epicenter/joejuarez-skills", "index_url": f"{RAW}/skills.json", "skills": skills}


if __name__ == "__main__":
    out = json.dumps(build(), indent=2, ensure_ascii=False) + "\n"
    if "--check" in sys.argv:
        current = (ROOT / "skills.json").read_text(encoding="utf-8") if (ROOT / "skills.json").exists() else ""
        sys.exit(0 if current == out else 1)
    (ROOT / "skills.json").write_text(out, encoding="utf-8")
    print(f"skills.json: {out.count(chr(34) + 'name' + chr(34))} skills")
