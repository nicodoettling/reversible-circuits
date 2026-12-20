"""Nonwriting reproduction from any directory."""
from pathlib import Path
import subprocess
import sys

FILES=[
    ('check_fold.py','fold.jsonl'),
    ('check_forests.py','forests.jsonl'),
    ('check_words.py','results.jsonl'),
    ('check_cards.py','cards.jsonl'),
    ('check_heat.py','heat.jsonl'),
    ('check_moves.py','moves.jsonl'),
    ('demo.py','explore.html'),
    ('walk.py 6 6 --mode word --steps 35 --seed 71|walk.py 6 6 --mode board --steps 140 --seed 71|walk.py 6 6 --seed 71','examples.jsonl')
]


if __name__=='__main__':
    root=Path(__file__).resolve().parent
    for commands,out in FILES:
        raw=b''.join(subprocess.check_output([sys.executable,'-B',*s.split()],cwd=root)
                     for s in commands.split('|'))
        if (root/out).read_bytes()!=raw:
            raise RuntimeError(f'{out} differs')
        print(out,len(raw.splitlines()),'matched',flush=True)
