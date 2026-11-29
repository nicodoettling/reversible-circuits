"""Verify and bind launch preparation; performs no inference or mathematics."""

import hashlib
import json
from pathlib import Path

PROJECT = Path('/home/nico/projects/research_projects/reversible_circuits')
CAMPAIGN = PROJECT / '.campaigns/k144-positive-20261129'
WORKTREE = CAMPAIGN / 'worktree'
ROOT = WORKTREE / 'research-campaigns/k144-positive-20261129'
cfg = json.loads((CAMPAIGN / 'campaign.json').read_text())
expected = dict(model='gpt-6.2-astra', reasoning_effort='ultra', agents=4,
                service_tier='default', attempt_seconds=18000,
                wrapup_seconds=1800, permission_profile='auto-review',
                memory_bytes=128 * 1024**3, job_memory_bytes=16 * 1024**3,
                quota_enabled=False, auto_restart=False, auto_resume_quota=False)
for key, value in expected.items():
    assert cfg[key] == value, key


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


assert digest(ROOT / 'MISSION.md') == digest(PROJECT / 'notes/k144-positive-construction-5h-20261129.md')
governance = ['AGENTS.md', 'GOAL_SPEC.md', 'HANDOFF.md',
              'notes/alternative-generator-hardness-20261114.md']
for name in governance:
    assert digest(PROJECT / name) == digest(WORKTREE / name), name
files = []
for path in sorted((ROOT / 'intake').rglob('*')):
    assert not path.is_symlink(), path
    if path.is_file():
        files.append(dict(path=str(path.relative_to(ROOT)), bytes=path.stat().st_size,
                          sha256=digest(path)))
assert files
cache = json.loads(Path('/home/nico/.codex/models_cache.json').read_text())
model = next(m for m in cache['models'] if m['slug'] == cfg['model'])
assert 'ultra' in {level['effort'] for level in model['supported_reasoning_levels']}
receipt = dict(status='prepared-not-launched', settings=expected,
               source_commit='748d4f7', prior_research_commit='0148aee66b24038296a9a34be9d02519dd9c9d96',
               mission_sha256=digest(ROOT / 'MISSION.md'),
               governance={name: digest(WORKTREE / name) for name in governance},
               intake_files=files,
               model_catalogue=dict(fetched_at=cache['fetched_at'],
                                    client_version=cache['client_version'],
                                    slug=model['slug'], effort='ultra'),
               guarantees=['No inference launched by preparation',
                           'No theorem certified by copying/hashing',
                           'Native goal, worker and sandbox smoke require launch evidence'])
(ROOT / 'evidence/preparation-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(dict(settings_ok=True, governance_ok=True, intake_files=len(files),
                      intake_bytes=sum(x['bytes'] for x in files), launched=False)))
