"""skillset.py — load and parse the canonical skills/ directory.

Every skill is a folder skills/<name>/SKILL.md with YAML frontmatter
(name, description, sources, report_count?) followed by a Markdown body.
This is the open "Agent Skills" format shared by Claude Code, OpenCode,
Codex CLI, and others — we only ever READ it here; adapters decide how to
re-express it for a given agent.
"""
from __future__ import annotations

import os
import re
from dataclasses import dataclass, field

FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*)$")


@dataclass
class Skill:
    name: str
    description: str
    sources: str
    report_count: str | None
    body: str
    path: str
    extra: dict = field(default_factory=dict)

    @property
    def dir_name(self) -> str:
        return os.path.basename(os.path.dirname(self.path))


def _split_frontmatter(raw: str) -> tuple[dict, str]:
    if not raw.startswith("---"):
        return {}, raw
    lines = raw.split("\n")
    close = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            close = i
            break
    if close is None:
        return {}, raw
    fm: dict = {}
    for line in lines[1:close]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = FRONTMATTER_KEY_RE.match(line)
        if m:
            val = m.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            fm[m.group(1)] = val
    body = "\n".join(lines[close + 1:]).strip("\n")
    return fm, body


def load_skill(skill_md_path: str) -> Skill:
    with open(skill_md_path, encoding="utf-8") as fh:
        raw = fh.read()
    fm, body = _split_frontmatter(raw)
    known = {"name", "description", "sources", "report_count"}
    extra = {k: v for k, v in fm.items() if k not in known}
    return Skill(
        name=fm.get("name", ""),
        description=fm.get("description", ""),
        sources=fm.get("sources", ""),
        report_count=fm.get("report_count"),
        body=body,
        path=skill_md_path,
        extra=extra,
    )


def discover_skills(skills_dir: str) -> list[Skill]:
    skills = []
    for entry in sorted(os.listdir(skills_dir)):
        skill_md = os.path.join(skills_dir, entry, "SKILL.md")
        if os.path.isfile(skill_md):
            skills.append(load_skill(skill_md))
    return skills
