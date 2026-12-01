"""Validate settings and archive selected committed context without inference."""

import hashlib
import io
import json
import subprocess
import tarfile
from pathlib import Path

PROJECT = Path('/home/nico/projects/research_projects/reversible_circuits')
IDENT = 'triangular-cnot-bridges-20261201'
CAMPAIGN = PROJECT / '.campaigns' / IDENT
WORKTREE = CAMPAIGN / 'worktree'
ROOT = WORKTREE / 'research-campaigns' / IDENT
SOURCES = [
    ('k144-excursion-audit-20261129', 'de3cfb4f1d1b647509e42568e3d70d8aee8d26fd', [
        'experiments/20261129-k144-excursion-audit/report.md',
        'experiments/20261129-k144-excursion-audit/claim-ledger.md',
        'research-campaigns/k144-excursion-audit-20261129/reconciliation.md',
        'research-campaigns/k144-excursion-audit-20261129/failure-registry.md',
        'research-campaigns/k144-excursion-audit-20261129/dependencies.md',
    ]),
    ('k144-hardness-linear-20261129', '9fe399aa9a10ca84731e617faaec75327538c72e', [
        'experiments/20261129-k144-hardness-linear/report.md',
        'research-campaigns/k144-hardness-linear-20261129/reconciliation.md',
        'research-campaigns/k144-hardness-linear-20261129/failure-registry.md',
    ]),
]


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
assert sha(ROOT / 'MISSION.md') == sha(PROJECT / 'notes/triangular-cnot-bridges-4h-20261201.md')
cache = json.loads(Path('/home/nico/.codex/models_cache.json').read_text())
model = next(item for item in cache['models'] if item['slug'] == settings['model'])
assert 'ultra' in {item['effort'] for item in model['supported_reasoning_levels']}

inventory = []
for name, commit, paths in SOURCES:
    assert git('rev-parse', commit).decode().strip() == commit
    destination = ROOT / 'intake' / 'context' / name
    assert not destination.exists(), 'Never overwrite frozen context'
    destination.mkdir(parents=True)
    archive = git('archive', '--format=tar', commit, *paths)
    with tarfile.open(fileobj=io.BytesIO(archive)) as bundle:
        for member in bundle:
            assert member.isfile() or member.isdir(), member.name
            assert not Path(member.name).is_absolute() and '..' not in Path(member.name).parts
        bundle.extractall(destination, filter='data')
    for path in paths:
        copied = destination / path
        original = git('show', commit + ':' + path)
        assert copied.read_bytes() == original, path
        inventory.append(dict(commit=commit, source_path=path,
                              copied_path=str(copied.relative_to(ROOT)),
                              bytes=len(original), sha256=sha(copied)))

governance = ['AGENTS.md', 'GOAL_SPEC.md', 'HANDOFF.md', 'PROJECT_MAP.md']
for name in governance:
    assert sha(PROJECT / name) == sha(WORKTREE / name), name
receipt = dict(status='prepared-not-launched', mathematical_certification=False,
               main_base_commit=cfg['initial_commit'], settings=settings,
               mission_sha256=sha(ROOT / 'MISSION.md'),
               governance={name: sha(WORKTREE / name) for name in governance},
               model_catalogue=dict(fetched_at=cache['fetched_at'], slug=model['slug'], effort='ultra'),
               coverage='Selected contextual summaries only, not the complete proof packets; no new acceptance',
               contextual_sources=inventory)
(ROOT / 'evidence' / 'preparation-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(dict(settings_ok=True, governance_ok=True, copied_files=len(inventory),
                      copied_bytes=sum(row['bytes'] for row in inventory), launched=False)))
