"""Scalar truth-table certificate audit, independent of core.py operations."""
import argparse
import itertools
import json
from pathlib import Path
import time


def alphabet(n):
    out=[]
    for t in range(n):
        other=[j for j in range(n) if j!=t]
        for k in range(min(n-1,2)+1):
            for ctrl in itertools.combinations(other,k):out.append((t,ctrl))
    return out


def truth(word,gates,n):
    out=[]
    for x in range(1<<n):
        value=x
        for gi in reversed(word):
            t,ctrl=gates[gi]
            if all((value>>c)&1 for c in ctrl):value^=1<<t
        out.append(value)
    return tuple(out)


def verify(start,path,target,gates,n,T):
    assert len(path)<=T
    w=list(start)
    cache={}
    for i,old,new in path:
        assert len(old) in (2,3,4,5) and len(old)==len(new)
        assert 0<=i<=len(w)-len(old) and w[i:i+len(old)]==old
        a,b=tuple(old),tuple(new)
        if a not in cache:cache[a]=truth(a,gates,n)
        if b not in cache:cache[b]=truth(b,gates,n)
        assert cache[a]==cache[b]
        w[i:i+len(old)]=new
    assert w==target
    return len(path)


def run(paths):
    start=time.perf_counter();records=successes=steps=0;files=[]
    for path in paths:
        per=0
        for line in Path(path).read_text().splitlines():
            rec=json.loads(line);n=rec['n'];gates=alphabet(n);T=rec['T']
            assert rec['true_seed']==rec['true_seed'][::-1]
            assert truth(rec['word'],gates,n)==tuple(range(1<<n))
            steps+=verify(rec['true_seed'],rec['true_history'],rec['word'],gates,n,T)
            if rec['success']:
                assert rec['recovered_palindrome']==rec['recovered_palindrome'][::-1]
                steps+=verify(rec['word'],rec['attack_certificate'],rec['recovered_palindrome'],gates,n,T)
                successes+=1
            records+=1;per+=1
        files.append({'path':str(path),'records':per})
    return {'status':'passed','records':records,'successful_attack_certificates':successes,'local_moves_checked':steps,
            'elapsed_seconds':time.perf_counter()-start,'files':files}


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('paths',nargs='+');p.add_argument('--output');args=p.parse_args()
    result=run(args.paths)
    if args.output:Path(args.output).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))
