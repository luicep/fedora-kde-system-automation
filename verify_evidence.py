#!/usr/bin/env python3
"""Verify packaged observations, not historical execution or original file authenticity."""
import json, hashlib, math
from pathlib import Path
E=Path(__file__).resolve().parent/'evidence'
def load(n):return json.loads((E/n).read_text())
def require(ok,label):
    if not ok:raise SystemExit('FAIL: '+label)
    print('PASS: '+label)
for n,h in load('integrity.json').items():
    if hashlib.sha256((E/n).read_bytes()).hexdigest()!=h:raise SystemExit('FAIL: '+n)
print('PASS: evidence integrity')
x=load('workstation-checks.json')
t=x['offline_test_run']; require(t['exit_code']==0 and sum(r['result']=='ok' for r in t['tests'])==11 and sum(r['result']=='skipped' for r in t['tests'])==3,'11 passed / 3 skipped')
require(sum(r['matches_reviewed_blob'] is True for r in x['source_files'])==2,'two exact reviewed blobs matched')
require(sum(x['original_asset_hash_matches'].values())==1,'one of two pinned assets matched; integration not run')
