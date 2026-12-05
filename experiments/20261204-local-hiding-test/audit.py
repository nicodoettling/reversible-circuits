"""Independent scalar checks of saved endpoints, frozen fibers and padding path."""
from collections import Counter
import gzip
import hashlib
import itertools
import json
import platform
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent


def alphabet(n):
    return [(t,cs) for t in range(n) for k in range(min(2,n-1)+1)
            for cs in itertools.combinations([c for c in range(n) if c!=t],k)]


def eval_word(gates, word, n):
    encoded = [(t,sum(1<<c for c in cs)) for t,cs in gates]
    out = []
    for start in range(1<<n):
        value = start
        for g in reversed(word):
            target, mask = encoded[g]
            if value & mask == mask:
                value ^= 1 << target
        out.append(value)
    return tuple(out)


def compose(p,q):
    return tuple(p[j] for j in q)


def inv(p):
    out = [0]*len(p)
    for i,j in enumerate(p):
        out[j] = i
    return tuple(out)


def local_change(gates,a,b,n):
    assert len(a)==len(b)
    for r in range(2,min(5,len(a))+1):
        for i in range(len(a)-r+1):
            if a[:i]==b[:i] and a[i+r:]==b[i+r:]:
                if eval_word(gates,a[i:i+r],n)==eval_word(gates,b[i:i+r],n):
                    return True
    return a==b


def main():
    checks = {}
    sources = []
    folder = HERE/'roles/empirical'
    for rawname,summaryname in [('samples.jsonl.gz','results.json'),
                                ('confirm-samples.jsonl.gz','confirm-results.json'),
                                ('n4-samples.jsonl.gz','n4-results.json')]:
        summary = json.loads((folder/summaryname).read_text())
        n = summary['n']
        gates = alphabet(n)
        cases = {c['name']:tuple(bytes.fromhex(c['endpoint'])) for c in summary['cases']}
        count = 0
        with gzip.open(folder/rawname,'rt') as stream:
            for line in stream:
                row = json.loads(line)
                assert eval_word(gates,list(bytes.fromhex(row['word'])),n)==cases[row['case']]
                count += 1
        assert count==summary['endpoint_checks']
        checks[rawname] = count
        sources.extend([folder/rawname,folder/summaryname])
    initial = json.loads((HERE/'canonical-results.json').read_text())
    expected = eval_word(alphabet(5),initial['starts'][0],5)
    for rawname in ('canonical-raw.jsonl','canonical-replication-raw.jsonl'):
        count = 0
        with (HERE/rawname).open() as stream:
            for line in stream:
                row = json.loads(line)
                assert eval_word(alphabet(5),row['word'],5)==expected
                count += 1
        checks[rawname] = count
        sources.append(HERE/rawname)
    frozen_path = HERE/'roles/invariants/frozen-results.json'
    frozen = json.loads(frozen_path.read_text())
    fibers = paths = 0
    for row in frozen['rows']:
        n = row['n']
        gates = alphabet(n)
        permutations = [eval_word(gates,[g],n) for g in range(len(gates))]
        # Independent count-only convolution; no history-core imports or word
        # bucket implementation. Counts retain multiplicity of distinct words.
        layers = [Counter({tuple(range(1<<n)):1})]
        for length in (1,2,3):
            counts = Counter()
            for p,weight in layers[-1].items():
                for g in permutations:
                    counts[compose(g,p)] += weight
            assert sum(counts.values())==len(gates)**length
            layers.append(counts)
        assert eval_word(gates,row['words'][0],n)==eval_word(gates,row['words'][1],n)
        for item in row['window_fibers']:
            r,i = item['r'],item['i']
            w = row['words'][item['word']][i:i+r]
            target = eval_word(gates,w,n)
            left = r//2
            count = sum(mult*layers[r-left].get(compose(inv(p),target),0)
                        for p,mult in layers[left].items())
            assert count==item['fiber_size']==1
            fibers += 1
        for name in ('padding2','padding4'):
            if name in row:
                path = row[name]['path']
                assert all(local_change(gates,a,b,n) for a,b in zip(path,path[1:]))
                assert row[name]['path_updates']==len(path)-1==3
                paths += 1
    sources.append(frozen_path)
    result = {'status':'passed','command':'python3 -B experiments/20261204-local-hiding-test/audit.py',
              'python':platform.python_version(),'dependencies':'standard library only',
              'seed':'none; deterministic saved-artifact replay',
              'repository_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
              'endpoint_snapshot_counts':checks,'endpoint_snapshots':sum(checks.values()),
              'independent_frozen_fiber_counts':fibers,'padding_paths':paths,
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'source_hashes':{str(p.relative_to(HERE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sources},
              'scope':'All saved endpoints, independent exact frozen-window counts, three-update padding paths; not a full replay of stochastic generation or the full connectivity enumeration'}
    (HERE/'audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('source_hashes',)}))


if __name__ == '__main__':
    main()
