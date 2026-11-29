"""Bind fixed-target preparation without inference or mathematical work."""

import hashlib
import json
from pathlib import Path

P = Path('/home/nico/projects/research_projects/reversible_circuits')
C = P / '.campaigns/k144-hardness-linear-20261129'
W = C / 'worktree'
R = W / 'research-campaigns/k144-hardness-linear-20261129'
cfg = json.loads((C / 'campaign.json').read_text())
expected = dict(model='gpt-6.2-astra', reasoning_effort='ultra', agents=4,
                service_tier='default', attempt_seconds=18000, wrapup_seconds=1800,
                memory_bytes=128 * 1024**3, job_memory_bytes=16 * 1024**3,
                permission_profile='auto-review', quota_enabled=False,
                auto_restart=False, auto_resume_quota=False)
for key, value in expected.items():
    assert cfg[key] == value, key


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


assert sha(R / 'MISSION.md') == sha(P / 'notes/k144-hardness-linear-5h-20261129.md')
governance = ['AGENTS.md', 'GOAL_SPEC.md', 'HANDOFF.md',
              'notes/alternative-generator-hardness-20261114.md']
for name in governance:
    assert sha(P / name) == sha(W / name), name
files = []
for path in sorted((R / 'intake').rglob('*')):
    assert not path.is_symlink(), path
    if path.is_file():
        files.append(dict(path=str(path.relative_to(R)), size=path.stat().st_size,
                          sha256=sha(path)))
assert files
cache = json.loads(Path('/home/nico/.codex/models_cache.json').read_text())
model = next(x for x in cache['models'] if x['slug'] == cfg['model'])
assert 'ultra' in {x['effort'] for x in model['supported_reasoning_levels']}
receipt = dict(status='prepared-not-launched', target='EXACT m=2lambda=36s; fixed public K144',
               settings=expected, source_commit='748d4f77d28ea9659b2ed50a3ebe0d913e6c216d',
               prior_result_commit='251c5e6d404523700ad211cae097735976907a63',
               mission_sha256=sha(R / 'MISSION.md'),
               governance={name: sha(W / name) for name in governance},
               model_catalogue=dict(fetched_at=cache['fetched_at'], slug=model['slug'], effort='ultra'),
               intake_files=files, no_inference=True, mathematical_certification=False)
(R / 'evidence/preparation-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(dict(settings_ok=True, governance_ok=True, intake_files=len(files),
                      intake_bytes=sum(x['size'] for x in files), launched=False)))
