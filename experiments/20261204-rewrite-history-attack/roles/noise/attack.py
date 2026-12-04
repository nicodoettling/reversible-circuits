"""Hard-budget any-witness noise attacks; stdlib, rightmost-first products."""
import argparse
import importlib.util
import itertools
import json
import math
from pathlib import Path
import random
import sys
import time

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('rewrite_core', HERE.parent/'routing'/'core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
Core, compose, inverse = core.Core, core.compose, core.inverse


def corrupt(word, t, d, seed):
    rng = random.Random(seed)
    marked = sorted(rng.sample(range(len(word)), t))
    out = list(word)
    for i in marked:
        out[i] = rng.randrange(d)
    return tuple(out), marked


def palindrome_repair(word):
    h = len(word)//2
    out = tuple(word[:h])+tuple(reversed(word[:h]))
    return out, sum(a != b for a,b in zip(out,word))


def free_repair(word):
    """Minimum edits to an involution word reducing by adjacent aa deletion.

    Interval DP finds an optimum noncrossing perfect pairing; unequal pair
    endpoints cost one substitution. O(m^3) time, O(m^2) memory.
    """
    m=len(word)
    dp={}; choice={}
    for i in range(m+1): dp[i,i]=0
    for length in range(2,m+1,2):
        for i in range(m-length+1):
            j=i+length
            cost,k=min((int(word[i]!=word[k])+dp[i+1,k]+dp[k+1,j],k)
                       for k in range(i+1,j,2))
            dp[i,j]=cost; choice[i,j]=k
    out=list(word)
    def assign(i,j):
        if i==j:return
        k=choice[i,j]; out[k]=out[i]
        assign(i+1,k);assign(k+1,j)
    assign(0,m)
    assert sum(a!=b for a,b in zip(out,word))==dp[0,m]
    return tuple(out),dp[0,m]


def free_route(c,word):
    """Route free-reducible word to all-one-gate palindrome via 2/3 moves.

    Extract an adjacent equal pair to the processed prefix, preserving the
    residual free-reducible word. At most h(h-1) slides plus h refreshes =h².
    """
    out=list(word); path=[]; m=len(word); processed=0
    while processed<m:
        pair=next((i for i in range(processed,m-1) if out[i]==out[i+1]),None)
        if pair is None: return None,None
        while pair>processed:
            i=pair-1; b,a,a2=out[i:i+3]; assert a==a2
            new=(a,a,b); old=tuple(out[i:i+3])
            if old!=new:path.append((i,old,new));out[i:i+3]=new
            pair-=1
        if out[processed]!=0:
            old=tuple(out[processed:processed+2]);new=(0,0)
            path.append((processed,old,new));out[processed:processed+2]=new
        processed+=2
    assert len(path)<=(m//2)**2
    assert c.verify_path(word,path,tuple(out),(m//2)**2)
    assert c.is_palindrome(out)
    return tuple(out),path


def syndrome_options(c, word):
    """Change at i by a gives E_i=P_i a g_i P_i^-1, P_i old prefix."""
    prefix = c.identity
    groups = []
    for i, old in enumerate(word):
        pinv = inverse(prefix)
        right = compose(c.gates[old],pinv)
        options = []
        for new, gate in enumerate(c.gates):
            if new == old:
                continue
            error = compose(prefix,compose(gate,right))
            options.append((error,inverse(error),new))
        groups.append(options)
        prefix = compose(prefix,c.gates[old])
    return groups, inverse(prefix)


def endpoint_repairs(c, word, budget, limit=16):
    """Enumerate up to limit <=3-gate repairs to identity, without original W.

    Full-table diagnostic: O((md)^2 * 2^n) time, O(md*2^n) memory for t=3.
    Does not give a short rewrite witness by itself.
    """
    if c.evaluate(word) == c.identity:
        yield tuple(word), ()
        return
    if budget <= 0:
        return
    groups, target = syndrome_options(c,word)
    seen = set()
    count = 0
    def finish(changes):
        out = list(word)
        for i,new in changes:
            out[i] = new
        out = tuple(out)
        assert c.evaluate(out) == c.identity
        return out
    singles = {}
    for i, options in enumerate(groups):
        for e, ei, new in options:
            singles.setdefault(e,[]).append((i,new))
            if e == target:
                changes = ((i,new),)
                out = finish(changes)
                if out not in seen:
                    seen.add(out); count += 1
                    yield out, changes
                    if count >= limit: return
    if budget <= 1:
        return
    for i, options in enumerate(groups):
        for e, ei, new in options:
            needed = compose(ei,target)
            for j,new2 in singles.get(needed,[]):
                if j <= i: continue
                changes = ((i,new),(j,new2))
                out = finish(changes)
                if out not in seen:
                    seen.add(out); count += 1
                    yield out, changes
                    if count >= limit: return
    if budget <= 2:
        return
    for i, options in enumerate(groups):
        for e, ei, new in options:
            partial = compose(ei,target)
            for j in range(i+1,len(word)):
                for f, fi, new2 in groups[j]:
                    needed = compose(fi,partial)
                    for k,new3 in singles.get(needed,[]):
                        if k <= j: continue
                        changes = ((i,new),(j,new2),(k,new3))
                        out = finish(changes)
                        if out not in seen:
                            seen.add(out); count += 1
                            yield out, changes
                            if count >= limit: return


def exact_checks():
    # Optimal repair checked against all palindromes over an abstract alphabet.
    cases = 0
    for d in (1,2,3):
        for h in range(4):
            pals = [p+p[::-1] for p in itertools.product(range(d),repeat=h)]
            for y in itertools.product(range(d),repeat=2*h):
                pal, dist = palindrome_repair(y)
                assert dist == min(sum(a != b for a,b in zip(y,p)) for p in pals)
                assert dist == h-sum(y[i] == y[-1-i] for i in range(h))
                repaired,cost=free_repair(y)
                stack=[]
                for a in repaired:
                    if stack and stack[-1]==a: stack.pop()
                    else: stack.append(a)
                assert not stack and cost<=dist
                cases += 1
    # Conditional on each fixed word/mask, touched-pair equalities are iid Ber(1/d).
    noise_cases = 0
    d,h = 2,3
    for w in itertools.product(range(d),repeat=2*h):
        for t in range(2*h+1):
            for mask in itertools.combinations(range(2*h),t):
                touched = sorted({min(i,2*h-1-i) for i in mask})
                counts = [0]*(len(touched)+1)
                for vals in itertools.product(range(d),repeat=t):
                    y=list(w)
                    for i,a in zip(mask,vals): y[i]=a
                    equal=sum(y[i] == y[-1-i] for i in touched)
                    counts[equal] += 1
                s=len(touched)
                for e, observed in enumerate(counts):
                    # Here p=1/2, denominator 2^s; all integer arithmetic.
                    assert observed * 2**s == math.comb(s,e)*2**t
                noise_cases += 1
    # Endpoint repair must recover every corrupt 2-gate sample on tiny n=2.
    c=Core(2)
    free_cases=0
    for m in (0,2,4,6):
        # Enumerate identity words in the free involution group for exact DP comparison.
        freely=[]
        for w in itertools.product(range(c.d),repeat=m):
            stack=[]
            for a in w:
                if stack and stack[-1]==a:stack.pop()
                else:stack.append(a)
            if not stack:freely.append(w)
        for y in itertools.product(range(c.d),repeat=m):
            repaired,cost=free_repair(y)
            assert cost==min(sum(a!=b for a,b in zip(y,w)) for w in freely)
            pal,path=free_route(c,repaired)
            assert pal is not None
            free_cases+=1
    endpoint_cases=0
    for seed in range(6):
        w,_,_=c.generate(6,30,seed)
        for t in (0,1,2,3):
            for mask in itertools.combinations(range(6),t):
                for vals in itertools.product(range(c.d),repeat=t):
                    y=list(w)
                    for i,a in zip(mask,vals): y[i]=a
                    repairs=list(endpoint_repairs(c,tuple(y),t,1))
                    assert repairs
                    out,_=repairs[0]
                    assert sum(a!=b for a,b in zip(out,y))<=t
                    endpoint_cases+=1
    return {'palindrome_cases':cases,'conditional_noise_cases':noise_cases,
            'endpoint_repair_cases':endpoint_cases,'free_repair_cases':free_cases,'status':'passed'}


def combine(n,trials=64,steps=32,cohort=''):
    sys.path.insert(0,str(HERE.parent/'routing'))
    spec=importlib.util.spec_from_file_location('routing_attack',HERE.parent/'routing'/'attack.py')
    route=importlib.util.module_from_spec(spec);spec.loader.exec_module(route)
    c=Core(n)
    tag=cohort+('' if (trials,steps)==(64,32) else f'_trials{trials}_steps{steps}')
    with open(HERE/f'combined_n{n}{tag}.jsonl','w') as stream:
        for line in (HERE/f'results_n{n}{cohort}.jsonl').read_text().splitlines():
            row=json.loads(line); successes=[]; start=time.perf_counter()
            for rank, repair in enumerate(row['endpoint_repairs']):
                word=tuple(repair['word'])
                pal,path,stats=route.random_refresh_route(c,word,row['T'],200000+row['seed']+1000*rank,
                                                         trials=trials,steps=steps)
                if pal is not None:
                    assert c.verify_path(word,path,pal,row['T'])
                    assert c.is_palindrome(pal)
                    assert sum(a!=b for a,b in zip(word,row['observed']))<=row['t']
                    successes.append({'rank':rank,'word':word,'palindrome':pal,
                        'path':path,'path_length':len(path),'is_original':repair['is_original'],**stats})
                    break
            result={'n':n,'m':row['m'],'T':row['T'],'t':row['t'],'seed':row['seed'],
                    'success':bool(successes),'certificates':successes,
                    'trials':trials,'steps':steps,
                    'source_file':f'results_n{n}{cohort}.jsonl',
                    'routing_seconds':time.perf_counter()-start,
                    'endpoint_seconds':row['endpoint_repair_seconds']}
            stream.write(json.dumps(result)+'\n');stream.flush()
            print(json.dumps({k:v for k,v in result.items() if k!='certificates'}),flush=True)


def sweep(n,seeds=64):
    c=Core(n);m=2*n*n;T=m*m;h=m//2
    ts=sorted(set([0,m//16,m//8,m//4,h-4,h-2,h-1,h]))
    with open(HERE/f'sweep_n{n}.jsonl','w') as stream:
        for seed in range(seeds):
            w,_,_=c.generate(m,T,300000+seed)
            for t in ts:
                if t<0:continue
                y,mask=corrupt(w,t,c.d,400000+seed*100+t)
                _,pd=palindrome_repair(y);repaired,fd=free_repair(y)
                pal,path=free_route(c,repaired)
                assert pal is not None and c.verify_path(repaired,path,pal,T)
                result={'n':n,'m':m,'T':T,'t':t,'seed':300000+seed,
                    'noise_seed':400000+seed*100+t,'palindrome_distance':pd,
                    'free_distance':fd,'palindrome_success':pd<=t,'free_success':fd<=t,
                    'free_route_length':len(path)}
                stream.write(json.dumps(result)+'\n');stream.flush()
    print(json.dumps({'n':n,'sweep_cases':seeds*len(ts)}),flush=True)


def benchmark(n,seeds,out_path):
    c=Core(n); m=2*n*n; T=m*m; t=m//16
    with open(out_path,'w') as stream:
        for seed in seeds:
            started=time.perf_counter()
            w,b,hist=c.generate(m,T,seed)
            gen_elapsed=time.perf_counter()-started
            y,mask=corrupt(w,t,c.d,100000+seed)
            pal,dist=palindrome_repair(y)
            started=time.perf_counter()
            repairs=list(endpoint_repairs(c,y,t,16))
            repair_elapsed=time.perf_counter()-started
            row={'n':n,'m':m,'T':T,'t':t,'seed':seed,'noise_seed':100000+seed,
                 'd':c.d,'word':w,'observed':y,'seed_word':b,'marked':mask,
                 'actual_changes':sum(a!=b for a,b in zip(w,y)),
                 'generator_history_length':len(hist),'generator_seconds':gen_elapsed,
                 'palindrome_distance':dist,'palindrome_success':dist<=t,
                 'endpoint_repair_seconds':repair_elapsed,
                 'endpoint_repairs':[{'word':p,'changes':ch,'is_original':p==w,
                      'palindrome_distance':palindrome_repair(p)[1]} for p,ch in repairs],
                 'endpoint_found_original':any(p==w for p,ch in repairs),
                 'endpoint_identity_only':True}
            stream.write(json.dumps(row)+'\n'); stream.flush()
            print(json.dumps({k:row[k] for k in ('n','seed','palindrome_distance','palindrome_success',
                     'generator_seconds','endpoint_repair_seconds','endpoint_found_original')}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--check',action='store_true')
    parser.add_argument('--combine',action='store_true');parser.add_argument('--sweep',action='store_true')
    parser.add_argument('--trials',type=int,default=64);parser.add_argument('--steps',type=int,default=32)
    parser.add_argument('--start',type=int,default=0);parser.add_argument('--cohort',default='')
    parser.add_argument('--n',type=int,default=4); parser.add_argument('--seeds',type=int,default=8)
    args=parser.parse_args()
    if args.check:
        start=time.perf_counter(); result=exact_checks(); result['seconds']=time.perf_counter()-start
        (HERE/'exact_checks.json').write_text(json.dumps(result,indent=2)+'\n'); print(result)
    elif args.combine:
        combine(args.n,args.trials,args.steps,args.cohort)
    elif args.sweep:
        sweep(args.n,args.seeds)
    else:
        benchmark(args.n,range(args.start,args.start+args.seeds),HERE/f'results_n{args.n}{args.cohort}.jsonl')
