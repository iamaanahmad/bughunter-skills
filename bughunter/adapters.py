"""Render agent-specific installation files into a staging directory only."""
from __future__ import annotations
from pathlib import Path
import json
import yaml
from .skillset import Skill

CODEX_DESC_LIMIT=1024
WINDSURF_RULE_CHAR_LIMIT=6000
SAFETY=('Authorized security review only. Confirm written scope and permission before sending any traffic. '
        'Default to local/read-only review; seek explicit approval for active checks. Stop on scope uncertainty; '
        'do not collect credentials or personal data. Report only redacted evidence. This instruction is not a sandbox.')


def _write(path, content):
    p=Path(path);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding='utf-8',newline='\n')


def render_skill_md(skill: Skill) -> str:
    fm={'name':skill.name,'description':skill.description,'license':'MIT' if skill.name=='authorized-review-plan' else 'See BUGHUNTER-NOTICE.txt for applicable terms'}
    metadata={}
    if skill.sources:metadata['sources']=skill.sources
    if skill.report_count is not None:metadata['report_count']=str(skill.report_count)
    for k,v in skill.extra.items():
        metadata[k]=v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,sort_keys=True)
    if metadata:fm['metadata']=metadata
    return '---\n'+yaml.safe_dump(fm,allow_unicode=True,sort_keys=False,width=4096)+'---\n\n'+'> '+SAFETY+'\n\n'+skill.body+'\n'


def _copy_resources(source, dest):
    source=Path(source);dest=Path(dest)
    for p in source.rglob('*'):
        if p.is_symlink():raise ValueError(f'Symlinked resource is not supported: {p.name}')
        if not p.is_file() or p.name=='SKILL.md':continue
        rel=p.relative_to(source);out=dest/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_bytes(p.read_bytes())


def _native(skills,dest):
    for s in skills:
        p=Path(dest)/s.dir_name
        _write(p/'SKILL.md',render_skill_md(s))
        _copy_resources(Path(s.path).parent,p)
    return len(skills)


def install_claude_code(skills,skills_src_dir,dest):return _native(skills,dest)
def install_agents_skills(skills,dest,truncate_for_codex=True):return _native(skills,dest)
def install_antigravity(skills,dest):return _native(skills,dest)
def install_hermes(skills,dest):return _native(skills,dest)
def install_kiro(skills,dest):
    # Native Kiro skills, not large always-on steering files.
    return _native(skills,dest)

def write_kiro_index(skills,dest):
    # Kept as a compatibility helper for legacy callers; the CLI uses native skills.
    _write(Path(dest)/'bughunter-catalog.md','# Bughunter skills catalog\n\n'+ '\n'.join('- '+s.name for s in skills)+'\n')


def install_windsurf(skills,dest):
    # Use native skill folders rather than truncating a rule mid-instruction.
    return _native(skills,dest)


def install_generic(skills,dest):
    out=Path(dest)
    count=_native(skills,out/'skills')
    _write(out/'INDEX.md','# Bughunter skills\n\n'+SAFETY+'\n\n'+'\n'.join(f'- [{s.name}](skills/{s.dir_name}/SKILL.md)' for s in skills)+'\n')
    return count
