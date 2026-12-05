"""Independent bitwise semantic checks of saved decoder outputs."""
import json
from pathlib import Path
import random
from attack import Program, coremod

HERE = Path(__file__).resolve().parent


def run_word(alphabet, w, x):
    for g in reversed(w):
        target, controls = alphabet[g]
        if all((x >> c) & 1 for c in controls):
            x ^= 1 << target
    return x


def main():
    records = []
    semantic_points = 0
    for filename in ('results-n4.jsonl','results-n5.jsonl','results-n5-heldout.jsonl'):
        data = [json.loads(s) for s in (HERE/filename).read_text().splitlines()]
        for r in data[1:]:
            c = coremod.Core(r['n'])
            p = Program(c,r['m'],r['T'],random.Random(r['seed']))
            assert [list(step) for step in p.steps] == r['R']
            assert p.b == r['b']
            B = tuple(r['C']+r['C'][::-1])
            assert p.apply(B) == tuple(r['W'])
            assert len(set(r['marked'])) == len(r['marked']) == r['t']
            assert all(y == w for i,(y,w) in enumerate(zip(r['Y'],r['W'])) if i not in r['marked'])
            sol = r['attack']['solution']
            assert sol is not None
            witness_B = tuple(sol['C']+sol['C'][::-1])
            assert p.apply(witness_B) == tuple(sol['W'])
            residual = sum(x!=y for x,y in zip(sol['W'],r['Y']))
            assert residual == sol['residual'] <= r['t']
            for x in range(1<<r['n']):
                assert run_word(c.alphabet,r['W'],x) == x
                assert run_word(c.alphabet,sol['W'],x) == x
                semantic_points += 2
            records.append(dict(n=r['n'],seed=r['seed'],residual=residual,original=sol['W']==r['W']))
    out = dict(status='pass',records=records,semantic_points=semantic_points,
               command='python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py',
               scope='Independent bitwise semantics, regenerated public program, re-encoded any-codeword witness, actual residual')
    (HERE/'audit-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='records'}))


if __name__ == '__main__':
    main()
