"""adapters.py — turn canonical Skill objects into each agent's native format.

Each adapter is pure: (skills, dest_dir) -> files written. No adapter mutates
the canonical skills/ tree. Where a harness has a hard constraint (Codex's
1024-char description limit, Windsurf's per-rule char cap) the adapter adjusts
its OWN copy only.
"""
from __future__ import annotations

import os
import shutil
import textwrap

from .skillset import Skill

CODEX_DESC_LIMIT = 1024
WINDSURF_RULE_CHAR_LIMIT = 6000  # soft safety margin under Windsurf's per-file cap


# --------------------------------------------------------------------------
# Shared helpers
# --------------------------------------------------------------------------

def _write(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def _truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return cut + "…"


def render_skill_md(skill: Skill) -> str:
    """Re-serialize a Skill back to a plain SKILL.md (used by passthrough copies)."""
    lines = ["---", f"name: {skill.name}", f"description: {skill.description}"]
    if skill.sources:
        lines.append(f"sources: {skill.sources}")
    if skill.report_count is not None:
        lines.append(f"report_count: {skill.report_count}")
    for k, v in skill.extra.items():
        lines.append(f"{k}: {v}")
    lines.append("---")
    lines.append("")
    lines.append(skill.body)
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------
# Claude Code / OpenCode / Codex CLI — native SKILL.md loaders
# --------------------------------------------------------------------------

def install_claude_code(skills, skills_src_dir: str, dest: str) -> int:
    """Claude Code reads ~/.claude/skills/<name>/SKILL.md verbatim."""
    count = 0
    for skill in skills:
        src_dir = os.path.dirname(skill.path)
        out_dir = os.path.join(dest, skill.dir_name)
        if os.path.isdir(out_dir):
            shutil.rmtree(out_dir)
        shutil.copytree(src_dir, out_dir)
        count += 1
    return count


def install_agents_skills(skills, dest: str, truncate_for_codex: bool = True) -> int:
    """Codex CLI + OpenCode shared path (~/.agents/skills/). Codex hard-rejects
    descriptions > 1024 chars, so this copy truncates — ~/.claude keeps full text."""
    count = 0
    for skill in skills:
        desc = _truncate(skill.description, CODEX_DESC_LIMIT) if truncate_for_codex else skill.description
        out = Skill(skill.name, desc, skill.sources, skill.report_count, skill.body, skill.path, dict(skill.extra))
        _write(os.path.join(dest, skill.dir_name, "SKILL.md"), render_skill_md(out))
        count += 1
    return count


def install_antigravity(skills, dest: str) -> int:
    """Google Antigravity reads ~/.gemini/config/skills/<name>/SKILL.md."""
    count = 0
    for skill in skills:
        _write(os.path.join(dest, skill.dir_name, "SKILL.md"), render_skill_md(skill))
        count += 1
    return count


def install_hermes(skills, dest: str) -> int:
    """Hermes Agent reads ~/.hermes/skills/<name>/SKILL.md."""
    count = 0
    for skill in skills:
        _write(os.path.join(dest, skill.dir_name, "SKILL.md"), render_skill_md(skill))
        count += 1
    return count


# --------------------------------------------------------------------------
# Kiro — project-local steering files, auto-included by description match
# --------------------------------------------------------------------------

def install_kiro(skills, dest: str) -> int:
    """Kiro steering files live at <workspace>/.kiro/steering/*.md. We emit one
    file per skill with `inclusion: auto` so Kiro loads it on demand via its
    disclose_context mechanism, matched against the `description` field — the
    same trigger text Claude Code uses, just expressed in Kiro's own frontmatter
    schema (name/description under inclusion: auto)."""
    count = 0
    for skill in skills:
        fm = [
            "---",
            f"inclusion: auto",
            f"name: {skill.name}",
            f'description: "{skill.description.replace(chr(34), chr(39))}"',
            "---",
            "",
            f"# {skill.name}",
            "",
            skill.body,
        ]
        _write(os.path.join(dest, f"{skill.dir_name}.md"), "\n".join(fm) + "\n")
        count += 1
    return count


def write_kiro_index(skills, dest: str) -> None:
    """A single always-on steering file listing every skill so Kiro (and the
    user) can see the catalog without loading every skill's full body."""
    lines = [
        "---",
        "inclusion: always",
        "---",
        "",
        "# bughunter-skills catalog",
        "",
        "This workspace has the bughunter-skills knowledge pack installed.",
        "Each skill below loads automatically (via disclose_context) when its",
        "description matches the current task — do not load a skill that is",
        "already in context, and do not guess at a skill's content before",
        "activating it.",
        "",
        "| Skill | Trigger (description) |",
        "|---|---|",
    ]
    for skill in skills:
        desc = skill.description.replace("|", "\\|").replace("\n", " ")
        lines.append(f"| `{skill.name}` | {desc[:160]} |")
    _write(os.path.join(dest, "bughunter-catalog.md"), "\n".join(lines) + "\n")


# --------------------------------------------------------------------------
# Windsurf — .windsurf/rules/*.md, Model Decision activation, char-capped
# --------------------------------------------------------------------------

def install_windsurf(skills, dest: str) -> int:
    """Windsurf rules use activation mode 'Model Decision' driven by a
    plain-English note plus a hard per-file character budget. Long skills are
    kept intact when possible; if a skill body exceeds the budget we keep the
    high-signal sections (everything up to '## Chains & Compositions' / '##
    Related Skills') and note the full file's location for manual follow-up."""
    count = 0
    for skill in skills:
        header = (
            "---\n"
            f"trigger: model_decision\n"
            f"description: {skill.description}\n"
            "---\n\n"
        )
        body = skill.body
        budget = WINDSURF_RULE_CHAR_LIMIT - len(header)
        if len(body) > budget:
            body = body[:budget].rsplit("\n", 1)[0]
            body += (
                "\n\n> Truncated to fit Windsurf's rule-file size limit. Full "
                f"skill: skills/{skill.dir_name}/SKILL.md in the bughunter-skills repo."
            )
        _write(os.path.join(dest, f"{skill.dir_name}.md"), header + body + "\n")
        count += 1
    return count


# --------------------------------------------------------------------------
# Generic / "other agents" — AGENTS.md-compatible flat knowledge pack
# --------------------------------------------------------------------------

def install_generic(skills, dest: str) -> int:
    """Any agent that reads plain files (or is pointed at a path by the user)
    can use this: an unmodified copy of skills/ plus an index. No proprietary
    frontmatter schema assumed — just directories of Markdown."""
    skills_out = os.path.join(dest, "skills")
    os.makedirs(skills_out, exist_ok=True)
    count = 0
    for skill in skills:
        _write(os.path.join(skills_out, skill.dir_name, "SKILL.md"), render_skill_md(skill))
        count += 1
    index_lines = [
        "# bughunter-skills — generic knowledge pack",
        "",
        "Point your agent's context/system-prompt/RAG config at this folder, or",
        "paste the relevant skills/<name>/SKILL.md into the chat when working on",
        "that vulnerability class. Each file is self-contained Markdown.",
        "",
        "## Catalog",
        "",
    ]
    for skill in skills:
        index_lines.append(f"- **{skill.name}** — {skill.description}")
    _write(os.path.join(dest, "INDEX.md"), "\n".join(index_lines) + "\n")
    return count
