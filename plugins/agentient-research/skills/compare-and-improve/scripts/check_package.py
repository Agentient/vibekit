#!/usr/bin/env python3
"""Verify packaged file hashes; --write-manifest is for deliberate release builds.

This detects accidental corruption, not authenticity. No network access is used.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
MANIFEST='PACKAGE-MANIFEST.json'
EXCLUDED_PARTS={'__pycache__','.git','.venv'}


def files() -> list[Path]:
    result=[]
    for path in ROOT.rglob('*'):
        relative=path.relative_to(ROOT)
        if set(relative.parts)&EXCLUDED_PARTS or path.name in (MANIFEST,'.DS_Store') or path.suffix=='.pyc':
            continue
        if path.is_symlink():
            raise ValueError(f'Symlink is not permitted in a release package: {relative}')
        if path.is_file():result.append(path)
    return sorted(result)


def entries() -> list[dict[str,str|int]]:
    return [{'path':p.relative_to(ROOT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files()]


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-manifest',action='store_true')
    args=parser.parse_args()
    try:
        text=(ROOT/'SKILL.md').read_text(encoding='utf-8')
        if not text.startswith('---\n'):raise ValueError('SKILL.md is missing YAML frontmatter')
        header=text.split('---',2)[1]
        name=re.search(r'^name: (.+)$',header,re.M)
        if not name or name.group(1)!=ROOT.name:raise ValueError('Skill name does not match its root directory')
        if args.write_manifest:
            payload={'skill':'compare-and-improve','version':'1.0.0','hash':'SHA-256','scope':'Every release file except this manifest, caches, virtual environments and repository metadata. Integrity, not authenticity.','entries':entries()}
            (ROOT/MANIFEST).write_text(json.dumps(payload,indent=2)+'\n')
        manifest=json.loads((ROOT/MANIFEST).read_text())
        actual=entries()
        if actual!=manifest['entries']:raise ValueError('Package contents differ from the manifest; inspect changes instead of trusting the release checksum')
        print(json.dumps({'verified':True,'files_checked':len(actual),'total_files_including_manifest':len(actual)+1,'note':'Hash integrity verified; no live model or Cowork installation test was performed.'},indent=2))
        return 0
    except (OSError,ValueError,KeyError) as exc:
        print(json.dumps({'verified':False,'error':str(exc)}));return 1

if __name__=='__main__':raise SystemExit(main())
