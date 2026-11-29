"""Copy exact committed research evidence and validate preparation, without inference."""

import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

PROJECT = Path('/home/nico/projects/research_projects/reversible_circuits')
IDENT = 'k144-excursion-audit-20261129'
CAMPAIGN = PROJECT / '.campaigns' / IDENT
WORKTREE = CAMPAIGN / 'worktree'
ROOT = WORKTREE / 'research-campaigns' / IDENT
COMMIT = '9fe399aa9a10ca84731e617faaec75327538c72e'
SOURCES = ['experiments/20261129-k144-hardness-linear',
           'research-campaigns/k144-hardness-linear-20261129']


def git(*args):
    return subprocess.check_output(['git', '-C', str(PROJECT), *args])


def sha(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


cfg = json.loads((CAMPAIGN / 'campaign.json').read_text())
settings = dict(agents=4, model='gpt-6.2-astra', reasoning_effort='ultra',
                service_tier='default', attempt_seconds=14400,
                wrapup_seconds=1800, memory_bytes=128 * 1024**3,
                job_memory_bytes=16 * 1024**3, permission_profile='auto-review',
                quota_enabled=False, auto_restart=False, auto_resume_quota=False)
for key, value in settings.items():
    assert cfg[key] == value, (key, cfg[key], value)
assert not (CAMPAIGN / 'attempts').exists(), 'Preparation must precede inference'
assert sha(ROOT / 'MISSION.md') == sha(PROJECT / 'notes/k144-excursion-audit-4h-20261129.md')
assert git('rev-parse', 'campaign/k144-hardness-linear-20261129').decode().strip() == COMMIT
cache = json.loads(Path('/home/nico/.codex/models_cache.json').read_text())
model = next(item for item in cache['models'] if item['slug'] == settings['model'])
assert 'ultra' in {item['effort'] for item in model['supported_reasoning_levels']}

destination = ROOT / 'intake' / 'previous'
assert not destination.exists(), 'Never overwrite an intake snapshot'
destination.mkdir(parents=True)
archive = git('archive', '--format=tar', COMMIT, *SOURCES)
with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
    for member in bundle:
        assert member.isfile() or member.isdir(), member.name
        assert not Path(member.name).is_absolute() and '..' not in Path(member.name).parts
    bundle.extractall(destination, filter='data')

inventory = []
for record in git('ls-tree', '-rz', COMMIT, *SOURCES).split(b'\0'):
    if not record:
        continue
    header, raw_name = record.split(b'\t', 1)
    mode, kind, oid = header.decode().split()
    assert kind == 'blob' and mode in {'100644', '100755'}, header
    name = raw_name.decode()
    path = destination / name
    assert path.is_file() and not path.is_symlink(), name
    data = path.read_bytes()
    actual_oid = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    assert actual_oid == oid, name
    inventory.append(dict(path=str(path.relative_to(ROOT)), bytes=len(data),
                          git_blob=oid, sha256=hashlib.sha256(data).hexdigest()))

governance = ['AGENTS.md', 'GOAL_SPEC.md', 'HANDOFF.md',
              'notes/alternative-generator-hardness-20261114.md']
for name in governance:
    assert sha(PROJECT / name) == sha(WORKTREE / name), name

base = destination / SOURCES[0]
entries = ['r1-established-reduction/report-003.md',
           'r1-established-reduction/polynomial_shape_001.py',
           'r1-established-reduction/composed_source_001.py',
           'coordinator/axis_stream_v1.py',
           'coordinator/spatial_phase_refresh_v4.py',
           'coordinator/full-frame-proof-v4.md']
receipt = dict(status='prepared-not-launched', mathematical_certification=False,
               source_commit=COMMIT, main_base_commit=cfg['initial_commit'],
               settings=settings, mission_sha256=sha(ROOT / 'MISSION.md'),
               governance={name: sha(WORKTREE / name) for name in governance},
               frozen_entries={name: sha(base / name) for name in entries},
               model_catalogue=dict(fetched_at=cache['fetched_at'], slug=model['slug'], effort='ultra'),
               archive_sha256=hashlib.sha256(archive).hexdigest(), files=inventory)
(ROOT / 'evidence' / 'preparation-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(dict(settings_ok=True, governance_ok=True, frozen_entries=len(entries),
                      copied_files=len(inventory), copied_bytes=sum(row['bytes'] for row in inventory),
                      launched=False)))
