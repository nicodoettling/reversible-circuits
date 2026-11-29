"""Bind prepared source snapshots and settings without launching inference."""

import hashlib
import json
from pathlib import Path

PROJECT = Path('/home/nico/projects/research_projects/reversible_circuits')
CAMPAIGN = PROJECT / '.campaigns/alt-hardness-5h-20261128'
WORKTREE = CAMPAIGN / 'worktree'
ROOT = WORKTREE / 'research-campaigns/alt-hardness-5h-20261128'


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


cfg = json.loads((CAMPAIGN / 'campaign.json').read_text())
expected = dict(model='gpt-6.2-astra', reasoning_effort='ultra', agents=4,
                service_tier='default', attempt_seconds=18000,
                wrapup_seconds=1800, permission_profile='auto-review',
                memory_bytes=128 * 1024**3, job_memory_bytes=16 * 1024**3,
                quota_enabled=False, auto_restart=False, auto_resume_quota=False)
for key, value in expected.items():
    assert cfg[key] == value, (key, cfg[key], value)
governance = ['AGENTS.md', 'GOAL_SPEC.md', 'HANDOFF.md',
              'notes/alternative-generator-hardness-20261114.md']
for name in governance:
    assert digest(PROJECT / name) == digest(WORKTREE / name)
    assert digest(PROJECT / name) == digest(ROOT / 'intake/governance' / name)
assert digest(PROJECT / 'notes/alternative-generator-hardness-5h-20261128.md') == digest(ROOT / 'MISSION.md')
files = []
for path in sorted((ROOT / 'intake').rglob('*')):
    assert not path.is_symlink(), path
    if path.is_file():
        files.append(dict(path=str(path.relative_to(ROOT)),
                          bytes=path.stat().st_size, sha256=digest(path)))
assert files
cache = json.loads(Path('/home/nico/.codex/models_cache.json').read_text())
model = next(m for m in cache['models'] if m['slug'] == cfg['model'])
assert 'ultra' in {level['effort'] for level in model['supported_reasoning_levels']}
receipt = dict(status='prepared-not-launched', settings=expected,
               source_commit='65affe4317e348c8d82ee4f1d0d7627e6ce85748',
               governance={name: digest(PROJECT / name) for name in governance},
               mission_sha256=digest(ROOT / 'MISSION.md'), intake_files=files,
               model_catalogue=dict(fetched_at=cache['fetched_at'],
                                    client_version=cache['client_version'],
                                    slug=model['slug'], effort='ultra'),
               limitations=['No inference or startup test',
                            'No mathematical certification',
                            'Fresh actual-sandbox smoke required after launch'])
(ROOT / 'evidence/preparation-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(dict(settings_ok=True, governance_ok=True,
                      intake_files=len(files), intake_bytes=sum(x['bytes'] for x in files),
                      model_listed=True, launched=False)))
