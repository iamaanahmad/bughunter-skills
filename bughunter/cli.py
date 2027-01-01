"""Portable, project-scoped installer for reviewed security knowledge files."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys
import tempfile
from . import adapters, managed, __version__
from .skillset import discover_skills,default_skills_dir

AGENTS={'claude':'.claude/skills','agents':'.agents/skills','kiro':'.kiro/skills','windsurf':'.windsurf/skills','antigravity':'.agents/skills','hermes':'.hermes/skills','generic':'bughunter-knowledge'}
GLOBAL={'claude':'.claude/skills','agents':'.agents/skills','kiro':'.kiro/skills','windsurf':'.codeium/windsurf/skills','antigravity':'.gemini/config/skills','hermes':'.hermes/skills'}
REVIEW={'authorized-review-plan','recon-scope-triage','evidence-hygiene','report-writing','triage-validation','bugcrowd-reporting'}


def resolve_dir(args):return Path(args.skills_dir) if getattr(args,'skills_dir',None) else default_skills_dir()

def choose(args):
    skills=discover_skills(str(resolve_dir(args)))
    if getattr(args,'skill',None):
        selected=set(args.skill);missing=selected-{s.name for s in skills}
        if missing:raise ValueError('Unknown skills: '+', '.join(sorted(missing)))
        skills=[s for s in skills if s.name in selected]
    elif getattr(args,'profile','review')=='review':skills=[s for s in skills if s.name in REVIEW]
    if not skills:raise ValueError('No matching skills in source directory')
    return skills


def destinations(args):
    agents=list(AGENTS) if args.agent=='all' else [args.agent];result={}
    if args.dest and len(agents)!=1:raise ValueError('--dest requires one agent; use --target for all')
    if args.dest and args.global_install:raise ValueError('--dest and --global are mutually exclusive')
    for agent in agents:
        if agent=='hermes' and not args.global_install and not args.dest:
            # Hermes global is intentionally opt-in; project discovery varies by version.
            if args.agent=='all':continue
            raise ValueError('Hermes requires an explicit --dest or --global (check configured skill directory).')
        if agent=='windsurf' and args.global_install:
            if args.agent=='all':continue
            raise ValueError('Use --dest with the skill directory your Windsurf version documents.')
        if args.global_install and agent=='generic':continue
        root=Path.home() if args.global_install else Path(args.target or '.')
        dest=Path(args.dest).expanduser() if args.dest else root/(GLOBAL[agent] if args.global_install else AGENTS[agent])
        dest=dest.absolute()
        result.setdefault(dest,agent)
    if not result:raise ValueError('No eligible destinations')
    return result


def add_notices(stage:Path,source:Path):
    # Custom sources must carry their own provenance; never silently label them.
    base=source.parent
    if not (base/'NOTICE').is_file():raise ValueError('Source distribution needs an accompanying NOTICE file')
    for name in ['NOTICE','LICENSE','LICENSE-CONTENT','LICENSE-UPSTREAM-MIT']:
        p=base/name
        if p.is_file():
            if p.is_symlink():raise ValueError('Symlinked notice is not permitted')
            (stage/('BUGHUNTER-'+name+'.txt')).write_bytes(p.read_bytes())
    provenance=base/'docs/PROVENANCE.md'
    if provenance.is_file() and not provenance.is_symlink():(stage/'BUGHUNTER-PROVENANCE.txt').write_bytes(provenance.read_bytes())


def install(args):
    skills=choose(args);destinations_map=destinations(args)
    with tempfile.TemporaryDirectory(prefix='bughunter-plan-') as t:
        planned=[]
        for i,(dest,agent) in enumerate(destinations_map.items()):
            stage=Path(t)/str(i);stage.mkdir()
            if agent=='generic':adapters.install_generic(skills,str(stage))
            else:adapters._native(skills,str(stage))
            add_notices(stage,resolve_dir(args));files=managed.stage_files(stage)
            prev,actions=managed.plan(dest,files);planned.append((dest,files,prev,actions))
        for dest,files,prev,actions in planned:
            if not args.dry_run:managed.apply(dest,files,prev,actions)
            counts={a:sum(1 for x,_ in actions if x==a) for a in ('create','update','unchanged')}
            print(f'{"Plan" if args.dry_run else "Installed"}: {dest} | {len(skills)} skills | {counts}')
    return 0


def list_skills(args):
    skills=discover_skills(str(resolve_dir(args)))
    selected=[s for s in skills if not args.search or args.search.casefold() in (s.name+' '+s.description).casefold()]
    if args.json:print(json.dumps([{'name':s.name,'description':s.description,'profile':'review' if s.name in REVIEW else 'reference'} for s in selected],ensure_ascii=False,indent=2))
    else:
        for s in selected: print(f'{s.name}\t{s.description[:110]}')
        print(f'{len(selected)} of {len(skills)} skills')
    return 0


def doctor(args):
    failed=False
    for dest in destinations(args):
        previous=managed.load_manifest(dest)
        if not previous:
            print(f'No managed installation: {dest}'); failed=True; continue
        bad=[]
        for rel,h in sorted(previous.items()):
            p=managed.checked_path(dest,rel)
            if not p.is_file() or managed.digest(p.read_bytes())!=h:bad.append(rel)
        print(f'{dest}: {len(previous)-len(bad)}/{len(previous)} files verified; {len(bad)} missing or modified')
        for rel in bad:print('  needs review:',rel)
        failed|=bool(bad)
    return int(failed)


def remove(args):
    for dest in destinations(args):
        removed,kept=managed.uninstall(dest,args.dry_run)
        print(f'{"Would remove" if args.dry_run else "Removed"} {len(removed)} managed files from {dest}; preserved {len(kept)} changed files')
    return 0


def lint(args):
    from . import lint_skills
    paths=args.paths or [str(p.parent) for p in resolve_dir(args).glob('*/SKILL.md')]
    if not paths:raise ValueError('No skill files to lint')
    return lint_skills.main(paths)


def target_options(p):
    p.add_argument('--agent',choices=[*AGENTS,'all'],required=True)
    p.add_argument('--target',help='Project root (default current directory)')
    p.add_argument('--dest',help='Explicit destination for one agent')
    p.add_argument('--global',dest='global_install',action='store_true',help='Explicitly opt in to a personal/global destination')
    p.add_argument('--dry-run',action='store_true',help='Preview changes without writing files')


def build_parser():
    p=argparse.ArgumentParser(prog='bughunter',description='Manage security-review skill files without executing them.')
    p.add_argument('--version',action='version',version=__version__)
    sub=p.add_subparsers(dest='command',required=True)
    pi=sub.add_parser('install');target_options(pi);pi.add_argument('--skills-dir');pi.add_argument('--profile',choices=['review','full'],default='review',help='Review is default; full is explicit opt-in');pi.add_argument('--skill',action='append',help='Explicitly select a skill (repeatable)');pi.set_defaults(func=install)
    pl=sub.add_parser('list');pl.add_argument('--skills-dir');pl.add_argument('--search');pl.add_argument('--json',action='store_true');pl.set_defaults(func=list_skills)
    pu=sub.add_parser('uninstall');target_options(pu);pu.set_defaults(func=remove)
    pd=sub.add_parser('doctor');target_options(pd);pd.set_defaults(func=doctor)
    pn=sub.add_parser('lint');pn.add_argument('paths',nargs='*');pn.add_argument('--skills-dir');pn.set_defaults(func=lint)
    return p


def main(argv=None):
    for out in (sys.stdout,sys.stderr):
        try:out.reconfigure(encoding='utf-8')
        except (AttributeError,ValueError):pass
    args=build_parser().parse_args(argv)
    try:return args.func(args)
    except (OSError,ValueError,TypeError) as exc:print(f'error: {exc}',file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())
