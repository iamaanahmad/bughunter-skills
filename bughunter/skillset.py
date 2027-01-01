"""Read skill metadata without executing skill instructions."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import re
import yaml

NAME = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')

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
        return Path(self.path).parent.name


def default_skills_dir() -> Path:
    root = Path(__file__).resolve().parent.parent
    for path in [root / 'bughunter_skill_data' / 'skills', root / 'skills']:
        if path.is_dir():
            return path
    raise ValueError('Skill data not found; reinstall a complete distribution or supply --skills-dir.')


def _split_frontmatter(raw: str) -> tuple[dict, str]:
    lines = raw.splitlines()
    if not lines or lines[0].strip() != '---':
        raise ValueError('Missing YAML frontmatter')
    try:
        close = lines.index('---', 1)
    except ValueError as exc:
        raise ValueError('Unclosed YAML frontmatter') from exc
    try:
        fm = yaml.safe_load('\n'.join(lines[1:close]))
    except yaml.YAMLError as exc:
        raise ValueError('Invalid YAML frontmatter') from exc
    if not isinstance(fm, dict):
        raise ValueError('Frontmatter must be a YAML mapping')
    return fm, '\n'.join(lines[close+1:]).strip('\n')


def load_skill(skill_md_path: str) -> Skill:
    p = Path(skill_md_path)
    if p.is_symlink() or p.parent.is_symlink():
        raise ValueError('Symlinked skill source is not supported')
    fm, body = _split_frontmatter(p.read_text(encoding='utf-8'))
    name, desc = fm.get('name'), fm.get('description')
    if not isinstance(name,str) or not NAME.fullmatch(name) or len(name)>64 or name!=p.parent.name:
        raise ValueError(f'Invalid skill name: {p.parent.name}')
    if not isinstance(desc,str) or not desc.strip() or len(desc)>1024:
        raise ValueError(f'Invalid description: {name}')
    known={'name','description','sources','report_count'}
    return Skill(name,desc,str(fm.get('sources','')),str(fm['report_count']) if fm.get('report_count') is not None else None,body,str(p),{k:v for k,v in fm.items() if k not in known})


def discover_skills(skills_dir: str) -> list[Skill]:
    root=Path(skills_dir)
    if not root.is_dir():
        raise ValueError(f'Skill directory not found: {root}')
    return [load_skill(str(p)) for p in sorted(root.glob('*/SKILL.md')) if p.is_file()]
