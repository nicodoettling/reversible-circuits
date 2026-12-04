"""Blind fixed-length routing attacks; every success has a verified certificate."""
import argparse
import json
import random
import time
import datetime
import resource
from pathlib import Path
from core import Core


def append_move(core, word, path, i, r, new):
    old=tuple(word[i:i+r]); new=tuple(new)
    assert len(new)==r and core.evaluate(old)==core.evaluate(new)
    if old!=new:
        path.append((i,old,new)); word[i:i+r]=new


def commute_reduce(core, initial, max_steps, rng, randomized=False):
    """Cancel in the partially commutative involution group; retain pair padding."""
    word=list(initial); path=[]; active=len(word)
    if core.is_palindrome(word):
        return tuple(word),path,0
    if not hasattr(core, '_commuting'):
        core._commuting=[[core.evaluate((a,b))==core.evaluate((b,a)) for b in range(core.d)] for a in range(core.d)]
    commuting=core._commuting
    while active:
        candidates=[]
        for i in range(active-1):
            a=word[i]
            for j in range(i+1,active):
                if word[j]==a:
                    candidates.append((j-i-1+active-j-1,i,j)); break
                if not commuting[a][word[j]]:
                    break
        if not candidates:
            return None, path, active
        if randomized:
            _,i,j=rng.choice(candidates)
        else:
            _,i,j=min(candidates)
        # Bring the matching gate left across commuting gates.
        for pos in range(j-1,i,-1):
            append_move(core,word,path,pos,2,word[pos:pos+2][::-1])
        # Move the cancelled pair through the active suffix using aab -> baa.
        pairpos=i
        while pairpos+2 < active:
            a,a2,b=word[pairpos:pairpos+3]; assert a==a2
            append_move(core,word,path,pairpos,3,(b,a,a))
            pairpos+=1
        active-=2
        if len(path)>max_steps:
            return None,path,active
    # All gates now occur in adjacent pairs. Nest them into a palindrome.
    left=0; right=len(word)
    while right-left>2:
        assert word[left]==word[left+1]
        pos=left+1
        while pos+2<right:
            a,b,b2=word[pos:pos+3]; assert b==b2
            append_move(core,word,path,pos,3,(b,b,a)); pos+=2
        left+=1; right-=1
    assert core.is_palindrome(word)
    if len(path)>max_steps:
        return None,path,0
    assert core.verify_path(initial,path,word,max_steps)
    return tuple(word),path,0


def random_refresh_route(core, initial, max_steps, seed, trials=64, steps=32):
    """Restarted exact-fiber perturbations, then try constructive cancellation."""
    rng=random.Random(seed)
    best=len(initial); attempted=0
    for trial in range(trials):
        w=list(initial); path=[]
        for turn in range(steps+1):
            result, tail, active=commute_reduce(core,w,max_steps-len(path),rng,randomized=trial%2==1)
            best=min(best,active); attempted+=1
            if result is not None:
                allpath=path+tail
                assert core.verify_path(initial,allpath,result,max_steps)
                return result,allpath,{'attempts':attempted,'min_unreduced':0}
            if turn==steps or len(path)>=max_steps: break
            # Focus a replacement on a blocked active prefix after reducing what is easy.
            if tail and len(path)+len(tail)<max_steps:
                for i,old,new in tail:
                    assert tuple(w[i:i+len(old)])==old
                    w[i:i+len(old)]=new
                path.extend(tail)
            usable=max(active,2)
            r=rng.choice([r for r in (2,3,4,5) if r<=usable])
            i=rng.randrange(usable-r+1)
            new=core.fiber_refresh(tuple(w[i:i+r]),rng)
            append_move(core,w,path,i,r,new)
    return None,[],{'attempts':attempted,'min_unreduced':best}



def template_route(core, initial, max_steps, seed, trials=16, steps=128):
    """Search full local fibers for immediate cancellation; perturb plateaus."""
    rng=random.Random(seed); best=len(initial); probes=0
    for trial in range(trials):
        w=list(initial); path=[]
        for turn in range(steps):
            pal,tail,active=commute_reduce(core,w,max_steps-len(path),rng)
            if pal is not None:
                final=path+tail
                assert core.verify_path(initial,final,pal,max_steps)
                return pal,final,{'attempts':probes,'min_unreduced':0}
            if len(path)+len(tail)>=max_steps: break
            for i,old,new in tail: w[i:i+len(old)]=new
            path.extend(tail);best=min(best,active)
            windows=[(i,r) for r in (3,4,5) if r<=active for i in range(active-r+1)]
            rng.shuffle(windows);progress=False
            for i,r in windows:
                old=tuple(w[i:i+r]);options,total=core.fiber_options(old)
                if total<=256:
                    candidates=[a+b for left,right,_ in options for a in left for b in right]
                    rng.shuffle(candidates)
                else:
                    candidates=list({core.fiber_refresh(old,rng) for _ in range(64)})
                for new in candidates:
                    if new==old: continue
                    w2=w[:];w2[i:i+r]=new;probes+=1
                    pal2,tail2,active2=commute_reduce(core,w2,max_steps-len(path)-1,rng)
                    if pal2 is not None or active2<active:
                        step=(i,old,new);path.append(step)
                        w=w2
                        if len(path)+len(tail2)>=max_steps: break
                        for j,before,after in tail2: w[j:j+len(before)]=after
                        path.extend(tail2);progress=True
                        if pal2 is not None:
                            assert core.verify_path(initial,path,pal2,max_steps)
                            return pal2,path,{'attempts':probes,'min_unreduced':0}
                        break
                if progress: break
            if not progress:
                # Include one padded square at the boundary when available.
                usable=min(len(w),active+2)
                for _ in range(4):
                    r=rng.choice([r for r in (2,3,4,5) if r<=usable]);i=rng.randrange(usable-r+1)
                    append_move(core,w,path,i,r,core.fiber_refresh(tuple(w[i:i+r]),rng))
                if len(path)>=max_steps: break
    return None,[],{'attempts':probes,'min_unreduced':best}


def run(args):
    profile_path=Path(args.output).with_suffix('.progress.log')
    def progress(stage,**extra):
        with profile_path.open('a') as log:
            log.write(json.dumps({'stage':stage,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'n':args.n,'peak_rss_kib':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**extra})+'\n')
    progress('start')
    core_start=time.perf_counter();core=Core(args.n)
    progress('core_built',seconds=time.perf_counter()-core_start)
    m=args.m or 2*args.n*args.n
    T=args.T if args.T is not None else m*m
    with open(args.output,'a',buffering=1) as out:
        for seed in args.seeds:
            start=time.perf_counter(); word,base,truth=core.generate(m,T,seed)
            gent=time.perf_counter()-start
            progress('generated',seed=seed,seconds=gent,true_history_length=len(truth))
            assert core.evaluate(word)==core.identity
            assert core.verify_path(base,truth,word,T)
            start=time.perf_counter()
            if args.method=='commute':
                result,path,active=commute_reduce(core,word,T,random.Random(seed+100000))
                extra={'attempts':1,'min_unreduced':active}
            elif args.method=='templates':
                result,path,extra=template_route(core,word,T,seed+100000,args.trials,args.steps)
            else:
                result,path,extra=random_refresh_route(core,word,T,seed+100000,args.trials,args.steps)
            elapsed=time.perf_counter()-start
            valid=result is not None and core.is_palindrome(result) and core.verify_path(word,path,result,T)
            record={'n':args.n,'m':m,'T':T,'seed':seed,'method':args.method,'trials':args.trials,'steps':args.steps,
                    'word':word,'true_seed':base,'true_history':truth,'true_history_length':len(truth),
                    'success':valid,'path_length':len(path) if valid else None,'attack_certificate':path if valid else None,
                    'recovered_palindrome':result,'generation_seconds':gent,'attack_seconds':elapsed,**extra}
            out.write(json.dumps(record)+'\n')
            progress('attack_completed',seed=seed,success=valid,seconds=elapsed)
            print(json.dumps({k:v for k,v in record.items() if k not in ('word','true_seed','true_history','attack_certificate','recovered_palindrome')}),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--n',type=int,required=True); p.add_argument('--m',type=int)
    p.add_argument('--T',type=int); p.add_argument('--seeds',type=int,nargs='+',default=[101,211,307])
    p.add_argument('--method',choices=['commute','refresh','templates'],default='commute')
    p.add_argument('--trials',type=int,default=64); p.add_argument('--steps',type=int,default=32)
    p.add_argument('--output',required=True);run(p.parse_args())
