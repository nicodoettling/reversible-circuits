"""Nonwriting replay from any directory. Run without Python optimization."""
from pathlib import Path
import subprocess
import sys

FILES = [('check_local.py','results.jsonl'),('check_fold.py','fold.jsonl'),
         ('check_surgery.py','surgery.jsonl'),('check_levels.py','levels.jsonl'),
         ('cut_scan.py','scan.jsonl')]

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    if not __debug__:
        raise RuntimeError("Enable assertions for the checks")
    for driver,saved in FILES:
        out=subprocess.check_output([sys.executable,'-B',driver],cwd=root)
        if out!=(root/saved).read_bytes():
            raise ValueError(f"{driver} differs from {saved}")
        print(driver,len(out.splitlines()),'matched',flush=True)
