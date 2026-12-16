"""Reproduce the deterministic audits without writing the working tree."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
FILES = [('verify.py','results.jsonl'),('clock_check.py','clocks.jsonl'),
         ('serial_check.py','serial.jsonl')]

if __name__=='__main__':
    for program,record in FILES:
        output = subprocess.check_output([sys.executable,'-B',program],cwd=HERE)
        if output!=(HERE/record).read_bytes():
            raise SystemExit(f'Output changed for {program}')
        print(f'{record} matched all {len(output.splitlines())} rows',flush=True)
