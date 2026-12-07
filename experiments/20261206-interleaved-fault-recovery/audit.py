"""Separate certificate, tiny decoder, counting and linear-algebra checks."""
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import check as c

HERE = Path(__file__).resolve().parent
rows = [json.loads(line) for line in (HERE/'results.jsonl').read_text().splitlines()]
certificates = decoder_cases = previous_certificates = 0
for row in rows:
    if row['kind'] == 'tiny_exhaustive':
        enc = c.Encoder(2)
        enc.m = 4
        for item in row['certificates']:
            target = tuple(item['target'])
            assert c.replay(enc,row['program'],item['source'],item['events']) == target
            got = c.decode_one(enc,row['program'],target)
            assert (got['source'] is not None) == (item['minimum_interleaved_faults'] <= 1)
            decoder_cases += 1
            certificates += 1
    elif row['kind'] == 'candidate_finite':
        enc = c.Encoder(row['n'])
        program = enc.program(row['program_seed'])
        assert hashlib.sha256(json.dumps(program,separators=(',',':')).encode()).hexdigest() == row['program_sha256']
        assert c.scalar(enc.core,row['source']) == enc.core.identity
        assert c.replay(enc,program,row['source'],row['events']) == tuple(row['target'])
        got = row['zero_one_decoder']
        if got['source'] is not None:
            assert len(got['events']) <= 1
            assert c.replay(enc,program,got['source'],got['events']) == tuple(row['target'])
            certificates += 1

# Read-only replay of four boundary certificates from the pre-existing note.
prior = HERE.parent/'20261206-noisy-history-assumptions/results.jsonl'
for line in prior.read_text().splitlines():
    row = json.loads(line)
    if row['kind'] != 'single_fault_recovery':
        continue
    enc = c.Encoder(row['n'])
    program = enc.program(row['program_seed'])
    assert c.replay(enc,program,row['recovered_source'],row['recovered_events']) == tuple(row['target'])
    previous_certificates += 1

# Exact integer/fraction volume bound; the power-16 comparison avoids roots.
volume = []
for n in (4,5,6,10,20):
    m=2*n*n
    d=(n**3-n*n+2*n)//2
    t=m//16
    L=(m*m-1)*m
    exact=Fraction(sum(math.comb(L,j)*(d-1)**j for j in range(t+1)), d**(m//2))
    simple=Fraction((t+1)*(L*d)**t,d**(m//2))
    assert exact <= simple < 1
    assert simple**16 <= (t+1)**16 * Fraction(2**17,n**15)**m
    volume.append(dict(n=n,m=m,d=d,t=t,L=L,
                       union_log2=math.log2(exact.numerator)-math.log2(exact.denominator),
                       simple_log2=math.log2(simple.numerator)-math.log2(simple.denominator),
                       verified=True))

# A distinct linear gate-list model with alphabet {I,NOT}. Each local map
# toggles two coordinates using a third, preserving their XOR/product.
m,T=4,6
steps=[(0,1,2),(1,2,3),(2,0,1),(3,1,2),(0,1,2),(1,2,3)]
def apply(x,seq):
    for a,b,d in seq:
        if (x >> a)&1:
            x ^= (1 << b) | (1 << d)
    return x
def h0(x):
    return (((x >> 0)^(x >> 3))&1) | ((((x >> 1)^(x >> 2))&1) << 1)
def h(x):
    return h0(apply(x,reversed(steps)))
slots=list(itertools.product(range(T-1),range(m)))
columns=[apply(1 << i,steps[s+1:]) for s,i in slots]
syndromes=[h(v) for v in columns]
linear_cases=0
for target in range(1 << m):
    for weight in range(3):
        for support in itertools.combinations(range(len(slots)),weight):
            effect=syndrome=0
            for j in support:
                effect ^= columns[j]
                syndrome ^= syndromes[j]
            source=apply(target^effect,reversed(steps))
            assert (h(target)==syndrome) == (h0(source)==0)
            actual=source
            for s,step in enumerate(steps):
                actual=apply(actual,[step])
                for j in support:
                    if slots[j][0]==s:
                        actual ^= 1 << slots[j][1]
            assert actual == target
            assert apply(source,steps).bit_count()%2 == source.bit_count()%2
            linear_cases += 1

result=dict(command='python3 -B experiments/20261206-interleaved-fault-recovery/audit.py',
            all_passed=True,replayed_new_certificates=certificates,
            exhaustive_zero_one_decoder_cases=decoder_cases,
            replayed_preexisting_boundary_certificates=previous_certificates,
            exact_linear_syndrome_cases=linear_cases,linear_m=m,linear_T=T,
            volume_bounds=volume)
(HERE/'audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
