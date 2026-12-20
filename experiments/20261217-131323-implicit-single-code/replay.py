"""Reproduce the archived checks without overwriting them."""
from pathlib import Path
import subprocess
import sys

FILES = [
    ('check_codes.py','codes.jsonl'),
    ('check_grouped.py','grouped.jsonl'),
    ('check_cursor.py','cursor.jsonl'),
    ('check_runs.py','results.jsonl'),
    ('check_observe.py','observe.jsonl'),
    ('walk.py 100 20 --seed 71 --count 2','example.jsonl'),
]


def run(command,filename):
    root=Path(__file__).resolve().parent
    data=subprocess.check_output([sys.executable,'-B',*command.split()],cwd=root)
    if data!=(root/filename).read_bytes():
        raise ValueError(f"{command} differs from {filename}")
    print(command,len(data.splitlines()),'matched',flush=True)


if __name__=='__main__':
    for command,filename in FILES:
        run(command,filename)
