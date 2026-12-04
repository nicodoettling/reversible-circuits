"""Capture stable source/output hashes and reproducible commands after the pass."""
import datetime
import hashlib
import json
import platform
import subprocess
from pathlib import Path

D=Path(__file__).resolve().parent
BASE='python3 -B experiments/20261204-noisy-code-attack-pass/roles/decoding/'
jobs=[
 ('exact.jsonl','decode.py exact --ns 16 24 32 48 64 --seeds 613 941 1249 --train 128 --holdout 256',0),
 ('bounded2.jsonl','decode.py bounded --ns 16 24 32 48 64 --seeds 613 941 1249 --radius 2 --holdout 128 --batch 16',0),
 ('identity.jsonl','decode.py exact --ns 16 32 64 --seeds 613 941 --train 64 --holdout 128 --control',0),
 ('exact80.jsonl','decode.py exact --ns 80 --seeds 613 941 1249 --train 128 --holdout 256',0),
 ('bounded-large.jsonl','decode.py bounded --ns 80 96 128 --seeds 613 941 --radius 2 --holdout 128 --batch 16',130),
 ('exact96.jsonl','stream_exact.py --n 96 --seeds 613 --train 16 --holdout 32 --chunk-power 20',0),
 ('exact96-second.jsonl','stream_exact.py --n 96 --seeds 941 --train 16 --holdout 32 --chunk-power 20',0),
 ('birthday.jsonl','birthday.py --ns 64 80 96 --seeds 613 941 1249 --trials 24',0),
 ('sampled.jsonl','sampled.py --ns 64 80 96 --seeds 613 941 --powers 8 12 16 18 20 --count 512',0),
 ('validation.jsonl','validate.py',0),
 ('collision-calibration.jsonl','collision_calibration.py',0),
 ('analytic-rates.jsonl','analytic_rates.py',0),
 ('upper-bound-validation.json','upper_bound_validate.py',0),
]
output=[]
for filename,command,status in jobs:
    path=D/filename
    rows=[json.loads(line) for line in path.read_text().splitlines()]
    first=rows[0]
    if filename.startswith('exact96'):
        assert any(row['kind']=='stream_exact' for row in rows), filename+' unfinished'
    output.append(dict(file=filename,command=BASE+command+' > '+str(path.relative_to(D.parents[3])),
                       recorded_start_utc=first.get('utc'),
                       last_output_utc=datetime.datetime.fromtimestamp(path.stat().st_mtime,datetime.timezone.utc).isoformat(),
                       exit_status=status,records=len(rows),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                       limitation='stopped after two n=80 cases on coordinator request; no n96/n128 result' if status else None))
sources={str(p.relative_to(D)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(D.glob('*.py'))}
manifest=dict(role='decoding',recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
              commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
              python=platform.python_version(),dependencies='standard library only',
              source_sha256=sources,core_sha256=hashlib.sha256((D.parents[1]/'core.py').read_bytes()).hexdigest(),
              commands=output,
              timing_note='Start UTC is recorded by metadata where present; last_output_utc is filesystem final-output mtime, not a separately measured process-exit timestamp. Exit statuses were observed using execution tools.',
              development_failures='Two initial parser failures (extra closing parentheses) occurred before any data; fixed before successful decode.py run. No runtime assertions failed.')
print(json.dumps(manifest,indent=2,sort_keys=True))
