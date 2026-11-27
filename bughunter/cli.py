"""cli.py — `bughunter install` entry point.

One cross-platform command (Windows/macOS/Linux, stdlib only) that installs
the bughunter-skills knowledge pack into any supported agent's native
loading path. Replaces a bash+pwsh script pair with a single tool.
"""
from __future__ import annotations

import argparse
import os
import sys

from . import adapters
from .skillset import discover_skills

def _configure_utf8_stdio() -> None:
    """Windows consoles default stdout/stderr to the system code page (cp1252),
    which crashes on the arrow/check/em-dash glyphs some skill descriptions and
    this CLI's own output use. Force UTF-8 so `bughunter list`/`install` never
    dies mid-run on a non-ASCII character."""
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


_configure_utf8_stdio()

HOME = os.path.expanduser("~")

AGENT_HOME_PATHS = {
    "claude": os.path.join(HOME, ".claude", "skills"),
    "agents": os.path.join(HOME, ".agents", "skills"),   # Codex CLI + OpenCode
    "antigravity": os.path.join(HOME, ".gemini", "config", "skills"),
    "hermes": os.path.join(HOME, ".hermes", "skills"),
}

ALL_AGENTS = ["claude", "agents", "antigravity", "hermes", "kiro", "windsurf", "generic"]


def _repo_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _resolve_skills_dir(args) -> str:
    return args.skills_dir or os.path.join(_repo_root(), "skills")


def cmd_install(args) -> int:
    skills_dir = _resolve_skills_dir(args)
    if not os.path.isdir(skills_dir):
        print(f"error: skills dir not found: {skills_dir}", file=sys.stderr)
        return 2
    skills = discover_skills(skills_dir)
    if not skills:
        print(f"error: no skills found under {skills_dir}", file=sys.stderr)
        return 2

    agent = args.agent
    targets = ALL_AGENTS if agent == "all" else [agent]
    project_root = os.path.abspath(args.target) if args.target else os.getcwd()

    print(f"bughunter install — {len(skills)} skills from {skills_dir}\n")

    installed = []
    for a in targets:
        if a == "claude":
            dest = args.dest or AGENT_HOME_PATHS["claude"]
            n = adapters.install_claude_code(skills, skills_dir, dest)
            installed.append((f"Claude Code ({dest})", n))
        elif a == "agents":
            dest = args.dest or AGENT_HOME_PATHS["agents"]
            n = adapters.install_agents_skills(skills, dest, truncate_for_codex=not args.no_truncate)
            installed.append((f"Codex CLI / OpenCode ({dest})", n))
        elif a == "antigravity":
            dest = args.dest or AGENT_HOME_PATHS["antigravity"]
            n = adapters.install_antigravity(skills, dest)
            installed.append((f"Google Antigravity ({dest})", n))
        elif a == "hermes":
            dest = args.dest or AGENT_HOME_PATHS["hermes"]
            n = adapters.install_hermes(skills, dest)
            installed.append((f"Hermes Agent ({dest})", n))
        elif a == "kiro":
            dest = args.dest or os.path.join(project_root, ".kiro", "steering")
            n = adapters.install_kiro(skills, dest)
            adapters.write_kiro_index(skills, dest)
            installed.append((f"Kiro ({dest})", n))
        elif a == "windsurf":
            dest = args.dest or os.path.join(project_root, ".windsurf", "rules")
            n = adapters.install_windsurf(skills, dest)
            installed.append((f"Windsurf ({dest})", n))
        elif a == "generic":
            dest = args.dest or os.path.join(project_root, "bughunter-knowledge")
            n = adapters.install_generic(skills, dest)
            installed.append((f"Generic / other agents ({dest})", n))
        else:
            print(f"warning: unknown agent '{a}' — skipping", file=sys.stderr)

    for label, n in installed:
        print(f"  \u2713 {label}: {n} skills")
    print("\nDone. See INSTALL.md for per-agent verification steps.")
    return 0


def cmd_list(args) -> int:
    skills_dir = _resolve_skills_dir(args)
    skills = discover_skills(skills_dir)
    for s in skills:
        print(f"{s.name}\t{s.description[:100]}")
    print(f"\n{len(skills)} skills total.", file=sys.stderr)
    return 0


def cmd_lint(args) -> int:
    from . import lint_skills
    return lint_skills.main(args.paths)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="bughunter", description="Install bughunter-skills into any coding agent.")
    sub = p.add_subparsers(dest="command", required=True)

    pi = sub.add_parser("install", help="Install the skill pack into one or more agents")
    pi.add_argument(
        "--agent", choices=ALL_AGENTS + ["all"], default="all",
        help="Which agent to install for (default: all)",
    )
    pi.add_argument("--target", help="Project root for project-scoped agents (Kiro, Windsurf, generic). Default: cwd")
    pi.add_argument("--dest", help="Override the destination directory explicitly")
    pi.add_argument("--skills-dir", help="Override the source skills/ directory")
    pi.add_argument("--no-truncate", action="store_true", help="Keep full descriptions in the Codex/OpenCode copy (may break strict Codex parsing)")
    pi.set_defaults(func=cmd_install)

    pl = sub.add_parser("list", help="List all skills and their trigger descriptions")
    pl.add_argument("--skills-dir", help="Override the source skills/ directory")
    pl.set_defaults(func=cmd_list)

    pln = sub.add_parser("lint", help="Run the quality/safety lint gate over skills/")
    pln.add_argument("paths", nargs="*", help="Specific skill dirs to lint (default: all)")
    pln.set_defaults(func=cmd_lint)

    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
