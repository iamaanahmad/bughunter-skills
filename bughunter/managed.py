"""Collision-safe file installation. All operations stay in the explicit destination."""
from __future__ import annotations
from pathlib import Path, PurePosixPath
import hashlib
import json
import os
import sys
import tempfile

MANIFEST='.bughunter-skills.json'


def digest(data: bytes) -> str:return hashlib.sha256(data).hexdigest()


def checked_path(root: Path, rel: str) -> Path:
    pp=PurePosixPath(rel)
    if not rel or pp.is_absolute() or '..' in pp.parts or '\\' in rel or ':' in rel or not pp.parts:
        raise ValueError('Invalid managed file path')
    # No symlink components, including the root and its existing ancestors.
    p=root.joinpath(*pp.parts)
    for q in (p,*p.parents):
        if q.is_symlink():
            # macOS exposes system-owned fixed aliases /var and /tmp. Accept only
            # these exact aliases when their target is the expected /private path.
            system_alias = (sys.platform=='darwin' and str(q) in ('/var','/tmp') and q.resolve()==Path('/private'+str(q)))
            if not system_alias:raise ValueError(f'Symlink not permitted: {q}')
        if getattr(q,'is_junction',lambda:False)():raise ValueError(f'Junction not permitted: {q}')
        if q!=p and q.exists() and not q.is_dir():raise ValueError(f'Parent is not a directory: {q}')
    return p


def load_manifest(dest: Path) -> dict[str,str]:
    p=checked_path(dest,MANIFEST)
    if not p.exists():return {}
    if not p.is_file():raise ValueError('Manifest is not a regular file')
    data=json.loads(p.read_text(encoding='utf-8'))
    if not isinstance(data,dict) or data.get('schema')!=1 or not isinstance(data.get('files'),dict):raise ValueError('Unsupported manifest; inspect it manually')
    for rel,h in data['files'].items():
        checked_path(dest,rel)
        if rel==MANIFEST or not isinstance(h,str) or len(h)!=64 or any(c not in '0123456789abcdef' for c in h):raise ValueError('Invalid manifest content')
    return data['files']


def stage_files(stage: Path) -> dict[str,bytes]:
    result={}
    for p in stage.rglob('*'):
        if p.is_symlink():raise ValueError('Symlinked staged artifact')
        if p.is_file():result[p.relative_to(stage).as_posix()]=p.read_bytes()
    return result


def plan(dest: Path, files: dict[str,bytes]) -> tuple[dict[str,str],list[tuple[str,str]]]:
    previous=load_manifest(dest); actions=[]
    for rel,content in sorted(files.items()):
        p=checked_path(dest,rel)
        if p.exists():
            if not p.is_file():raise ValueError(f'File collision: {p}')
            actual=digest(p.read_bytes());old=previous.get(rel)
            if old is None:raise ValueError(f'Unmanaged existing file: {p}. Choose another destination; nothing overwritten.')
            if old!=actual:raise ValueError(f'Locally modified managed file: {p}. Review manually; nothing overwritten.')
            actions.append(('unchanged' if actual==digest(content) else 'update',rel))
        else:actions.append(('create',rel))
    # Retain prior entries not part of this selected profile; uninstall can safely remove them.
    return previous,actions


def atomic_write(path:Path,data:bytes):
    path.parent.mkdir(parents=True,exist_ok=True)
    fd,name=tempfile.mkstemp(prefix='.bughunter-',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:f.write(data)
        os.replace(name,path)
    finally:
        if os.path.exists(name):os.unlink(name)


def apply(dest:Path,files:dict[str,bytes],previous:dict[str,str],actions:list[tuple[str,str]]):
    # Recheck before any writes; no destructive directory replacement.
    again,checked=plan(dest,files)
    if again!=previous or checked!=actions:raise ValueError('Destination changed during planning; retry')
    for action,rel in actions:
        if action!='unchanged':atomic_write(checked_path(dest,rel),files[rel])
    updates={**previous,**{rel:digest(v) for rel,v in files.items()}}
    atomic_write(checked_path(dest,MANIFEST),(json.dumps({'schema':1,'files':updates},indent=2,sort_keys=True)+'\n').encode())


def uninstall(dest:Path,dry_run:bool=False):
    previous=load_manifest(dest); kept={};removed=[]
    for rel,h in sorted(previous.items()):
        p=checked_path(dest,rel)
        if not p.exists():continue
        if not p.is_file() or digest(p.read_bytes())!=h:kept[rel]=h;continue
        removed.append(rel)
        if not dry_run:p.unlink()
    if not dry_run and previous:
        p=checked_path(dest,MANIFEST)
        if kept:atomic_write(p,(json.dumps({'schema':1,'files':kept},indent=2,sort_keys=True)+'\n').encode())
        else:p.unlink(missing_ok=True)
    return removed,list(kept)
