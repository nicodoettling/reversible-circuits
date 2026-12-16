"""Reproduce all deterministic logs without replacing tracked evidence."""
import subprocess
from pathlib import Path
import sys

FILES = [
    ('check', 'results'), ('carrier', 'carrier'), ('replica_check', 'replicas'),
    ('release', 'release'), ('reverse_check', 'reverse'), ('profiles', 'profiles'),
    ('tree_check', 'tree'), ('survivor_check', 'survivors'), ('long_check', 'long'),
    ('spectrum', 'spectrum'), ('fixed_check', 'fixed'), ('linear_check', 'linear'),
]


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    for script, data in FILES:
        received = subprocess.check_output(
            [sys.executable, '-B', script + '.py'], cwd=here)
        if received != (here / (data + '.jsonl')).read_bytes():
            raise SystemExit('replay differs for ' + script)
        print(script, len(received.splitlines()), 'matched', flush=True)
