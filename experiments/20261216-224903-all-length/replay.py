"""Nonwriting reproduction of every saved JSONL stream."""
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
FILES = {
    'counts':'check_counts.py',
    'diagrams':'check_diagrams.py',
    'inverse':'check_inverse.py',
    'clock':'check_clock.py',
    'example':'sample.py 10 16 --count 2 --seed 71',
    'rooted':'rooted.py',
    'seam':'seam_check.py',
    'results':'check_sampler.py',
}


def main():
    names=sys.argv[1:] or FILES
    for name in names:
        cmd=FILES[name]
        ref=(HERE/(name+'.jsonl')).read_bytes()
        data=subprocess.check_output([sys.executable,'-B',*cmd.split()],cwd=HERE)
        if ref!=data:
            raise SystemExit('output changed in '+name)
        print(name,len(data.splitlines()),'rows matched',flush=True)


if __name__=='__main__':
    main()
