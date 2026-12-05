"""Independent tiny checker for n=4 additive-invariant proof certificate."""
import hashlib
import json
from pathlib import Path
import platform
import subprocess


def evaluate(alphabet, word, x):
    for gi in reversed(word):
        target, controls = alphabet[gi]
        if all((x >> c) & 1 for c in controls):
            x ^= 1 << target
    return x


def main():
    here = Path(__file__).resolve().parent
    raw = json.loads((here / 'results-n4-r5.json').read_text())
    alphabet = raw['alphabet']
    basis = {}
    count = 0
    for w in raw['independent_relation_witnesses']:
        left, right = w['left'], w['right']
        assert len(left) == len(right) <= 4
        for x in range(16):
            assert evaluate(alphabet, left, x) == evaluate(alphabet, right, x)
            count += 1
        mask = 0
        for g in left + right:
            mask ^= 1 << g
        assert mask == w['mask']
        while mask:
            p = mask.bit_length()-1
            if p not in basis:
                basis[p] = mask
                break
            mask ^= basis[p]
    assert len(basis) == len(alphabet)-1 == 27
    assert all(v.bit_count() % 2 == 0 for v in basis.values())
    frozen=json.loads((here / 'frozen-results.json').read_text())
    n3=json.loads((here / 'results-n3-r5.json').read_text())
    path=frozen['rows'][0]['padding2']['path']
    path_checks=0
    for u,v in zip(path,path[1:]):
        changes=[i for i in range(len(u)) if u[i]!=v[i]]
        lo,hi=min(changes),max(changes)+1
        assert hi-lo in (2,3,4,5)
        for x in range(8):
            assert evaluate(n3['alphabet'],u[lo:hi],x)==evaluate(n3['alphabet'],v[lo:hi],x)
            path_checks+=1
    result = {'status':'passed', 'padding_path_updates':len(path)-1,
              'padding_path_input_checks':path_checks, 'rank':len(basis), 'gates':len(alphabet),
              'truth_table_equalities':count,
              'method':'Independent bitwise gate evaluation and GF2 elimination, no imported core',
              'python':platform.python_version(), 'seed':'none; deterministic exhaustive certificate',
              'dependencies':'stdlib only',
              'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'command':'python3 -B experiments/20261204-local-hiding-test/roles/invariants/certificate.py'}
    (here / 'certificate-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))

if __name__ == '__main__':
    main()
