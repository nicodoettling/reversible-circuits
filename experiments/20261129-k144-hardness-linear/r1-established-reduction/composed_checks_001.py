"""Exact composed residual/class counts, balanced necklaces and true active G clocks."""
from collections import Counter
from itertools import permutations,product
import json
import platform
import random
import sys
sys.dont_write_bytecode=True
import clock_shuffle_001 as clock
import composed_001 as joint
from conjugacy_001 import normal_class
from quotient_001 import prior
from relative_001 import Relative
from necklace_001 import necklace


def native():
    lid=prior.literal.ID
    b,c=(lid[i,0,1,"B"] for i in range(2))
    a=lid[0,1,0,"I"]
    result=[]
    for alphabet,k,nmax in (((b,c),4,7),((a,b,c),2,5)):
        space=Relative(15,alphabet)
        short=joint.short_table(15,k,alphabet)
        targets=[((),0),space.value((b,c,b,c))]
        for n in range(nmax+1):
            cap=max(0,n-1)
            for pref in ((),(b,)) if n else ((),):
                slots=[(x,) for x in pref]+[alphabet]*(n-len(pref))
                ref=Counter()
                words={}
                for w in product(*slots):
                    z=joint.erase(w,short,k)
                    if len(z)>cap:
                        continue
                    state=space.value(z)
                    for target in targets:
                        for phase in space.states:
                            q=state[0],phase
                            if q[0] and len(q[0])<2:
                                continue
                            try:
                                named=normal_class(space,q)
                            except ValueError:
                                continue
                            if named==normal_class(space,target):
                                ref[target,True]+=1
                                if phase==state[1]:
                                    ref[target,False]+=1
                                    words.setdefault(target,[]).append(w)
                reg=joint.Residual(slots,short,k,cap)
                chart=joint.Geometric(space,reg)
                for q in targets:
                    for allph in (False,True):
                        assert chart.count(q,allph)==ref[q,allph],(alphabet,n,q,pref,allph,chart.count(q,allph),ref[q,allph])
                    if not pref and n==nmax and words.get(q):
                        for rank in (0,len(words[q])//2,len(words[q])-1):
                            assert joint.unrank(space,short,k,cap,n,q,rank)==sorted(words[q])[rank]
                if n==nmax and not pref:
                    result.append([len(alphabet),k,n,len(reg.edges),[chart.count(q) for q in targets]])
    return result


def shuffled():
    d,r=3,1
    chart=clock.RegularNecklace(r,d)
    raw=sorted(tuple(a+b) for a in permutations(range(d)) for b in permutations(range(d)))
    ranked=sorted(raw,key=lambda w:(len(necklace(w)),necklace(w),w))
    for i,w in enumerate(ranked):
        assert chart.unrank(i)==w
    return [len(ranked),len(set(map(necklace,ranked)))]


def physical():
    out=[]
    for s in (17,25):
        rng=random.Random(s+29911)
        a=clock.clock(s,0,0)
        b=clock.clock(s,1,1)
        for h,t in ((0,1),(2,3)):
            seq=(h,t,h,t,t,h)
            # A_true uses each local ordered bank once forward, then inverse in another shuffle.
            u=clock.clock(s,h,0)
            v=clock.clock(s,h,1)
            z=clock.clock(s,t,0)
            w=u+z+v+u[:0]+z[::-1]+v[::-1]+u[::-1]
            for _ in range(3):
                p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
                assert prior.apply_point(s,w,p)==p
        for h in (0,1):
            for bit in (0,1):
                w=clock.clock(s,h,bit)
                subs=[]
                for x in w+(prior.literal.ID[h,1,2,"G"],):
                    if x%4==3:
                        assert clock.clean_nong(s,tuple(subs))==tuple(subs)
                        subs=[]
                    else:
                        subs.append(x)
                assert sum(x%4==2 for x in w)%2==1
        # Same source/target clock input, change only an off-axis low control.
        p=(1+(1<<s),1,1,1,1,1)
        q=p[:1]+(2,)+p[2:]
        first=prior.apply_point(s,a,p)[0]
        second=prior.apply_point(s,a,q)[0]
        assert first!=second
        out.append([s,len(a),len(b),len(clock.control(s,0)),(first^second).bit_count()])
    return out


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"composed":native(),"balanced":shuffled(),"active_clocks":physical()},sort_keys=True))
