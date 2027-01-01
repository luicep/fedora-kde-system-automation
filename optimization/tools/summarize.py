#!/usr/bin/env python3
"""Recompute historical evidence figures only; no network, writes or hardware changes."""
import json
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'evidence'
def load(name):return json.loads((E/name).read_text())
d=load('workstation-checks.json')
c=d['offline_test_run']['counts'];assert c=={'ok':11,'skipped':3}
print(json.dumps({'rpm_count':d['current_rpm_count'],'unit_file_count':d['system_unit_file_count'],'passed':c['ok'],'skipped':c['skipped'],'live_migration_verified':False},indent=2))
