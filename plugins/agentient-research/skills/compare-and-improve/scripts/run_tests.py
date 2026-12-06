#!/usr/bin/env python3
"""Run deterministic regressions and optionally write an honest JSON build report."""
from __future__ import annotations
import argparse
import hashlib
import importlib.metadata
import json
import platform
import sys
import time
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def version(name: str) -> str | None:
    try:return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:return None

def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args()
    sys.path.insert(0,str(ROOT/'scripts'))
    suite=unittest.defaultTestLoader.discover(str(ROOT/'tests'),pattern='test_*.py')
    start=time.monotonic()
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    report={'skill':'compare-and-improve','version':'1.0.0','executed_at':datetime.now(timezone.utc).isoformat(),'environment':{'python':platform.python_version(),'platform':platform.platform(),'jsonschema':version('jsonschema'),'PyYAML':version('PyYAML')},'tests_run':result.testsRun,'passed':result.testsRun-len(result.failures)-len(result.errors)-len(result.skipped),'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'elapsed_seconds':round(time.monotonic()-start,3),'success':result.wasSuccessful(),'details':{'failures':[{'test':str(t),'traceback':tb} for t,tb in result.failures],'errors':[{'test':str(t),'traceback':tb} for t,tb in result.errors],'skips':[{'test':str(t),'reason':why} for t,why in result.skipped]},'fixtures':sorted(p.name for p in (ROOT/'fixtures').iterdir() if (p/'input.json').exists()),'live_model_runs':0,'cowork_installation_tested':False,'test_scope':'Deterministic schema/policy tests and replays of authored stage outputs. Not a semantic quality benchmark or live Cowork compatibility test.','runtime_sha256':hashlib.sha256((ROOT/'scripts/egcrs.py').read_bytes()).hexdigest()}
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ['tests_run','passed','failures','errors','skipped','success','live_model_runs','cowork_installation_tested']},indent=2))
    return 0 if result.wasSuccessful() else 1

if __name__=='__main__':raise SystemExit(main())
