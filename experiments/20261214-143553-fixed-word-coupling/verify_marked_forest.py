"""Exact local falsification checks for the marked-forest proof.
No sampling kernel is changed. Products act rightmost first.
"""
import itertools
import json
import platform
import subprocess
from collections import Counter
from fractions import Fraction


def mul(p,q):
    return tuple(p[q[i]] for i in range(len(p)))


def trans(n,u,v):
    p=list(range(n));p[u],p[v]=p[v],p[u];return tuple(p)


def cycles(q):
    out=[];seen=set()
    for i in range(len(q)):
        if i not in seen:
            c=[];j=i
            while j not in seen:
                c.append(j);seen.add(j);j=q[j]
            out.append(c)
    return out


def instruction(q,i,j,eta):
    x=q.index(i)
    return mul(q, trans(len(q),x,j) if x!=j else eta)


def edge(u,v):
    assert u!=v
    return tuple(sorted((u,v)))


def check_forest(q,forest):
    cs=cycles(q);component={x:k for k,c in enumerate(cs) for x in c}
    parent=list(range(len(q)))
    def root(x):
        while parent[x]!=x:x=parent[x]
        return x
    assert len(forest)<=len(q)-len(cs)
    for u,v in forest:
        assert component[u]==component[v]
        x,y=root(u),root(v);assert x!=y;parent[x]=y


def run(n):
    a=trans(n,0,1);e=tuple(range(n));edges=list(itertools.combinations(range(n),2))
    etas=[trans(n,*x) for x in edges];counts=Counter()
    specs=[('ordinary',u,v,eta) for u,v in [(0,1),(1,0)] for eta in etas]
    specs += [('fallback',j,j,a) for j in range(n)]
    for q in itertools.permutations(range(n)):
        cs=cycles(q);b=n-len(cs)
        if not b or b%2:continue
        component={x:k for k,c in enumerate(cs) for x in c}
        marks=[(u,v) for u,v in edges if component[u]==component[v]]
        # Maximal path forests stress both deletion and contraction.
        forest={edge(c[i],c[i+1]) for c in cs for i in range(len(c)-1)}
        check_forest(q,forest)
        for kind,u,v,eta in specs:
            r=mul(a,instruction(q,u,v,eta));b1=n-len(cycles(r));assert b1<=b and (b-b1)%2==0
            counts['instructions']+=1
            if b1<b:counts['drops']+=1;continue
            if kind=='ordinary':
                f=lambda x:u if x==v else x
                same=component[0]==component[1]
                if same:
                    assert q.index(u)==v
                    consumed={z for z in forest if component[z[0]]==component[0]}
                    if len(cs[component[0]])==2:assert len(consumed)<=1
                    new=forest-consumed
                    safe=[z for z in marks if component[z[0]]!=component[0]]
                    counts['resets']+=1
                else:
                    new={edge(f(x),f(y)) for x,y in forest}
                    assert len(new)==len(forest)
                    safe=marks
            else:
                f=lambda x:a[x]
                if q[u]!=u:
                    remain={z for z in forest if u not in z}
                    new={edge(f(x),f(y)) for x,y in remain}
                    assert (0,1) not in new
                    new.add((0,1))
                else:new={edge(f(x),f(y)) for x,y in forest}
                safe=[z for z in marks if u not in z]
            check_forest(r,new)
            cr={x:k for k,c in enumerate(cycles(r)) for x in c}
            for x,y in safe:
                assert f(x)!=f(y) and cr[f(x)]==cr[f(y)]
                counts['marked_pair_checks']+=1
    return dict(check='marked_forest_local_rules',N=n,counts=dict(counts),status='passed')


def voter(n,word):
    # Distribution over backward color assignments. Precomposition copies or swaps endpoints.
    alpha=Fraction(n*n-n,n*n-2)
    states={tuple(range(n)):Fraction(1)};sum_disagree=Fraction(0)
    for u,v in reversed(word):
        nxt={}
        for colors,p in states.items():
            if colors[u]!=colors[v]:sum_disagree+=p
            for orient in [(u,v),(v,u)]:
                a,b=orient;c=list(colors);c[b]=c[a];c=tuple(c)
                nxt[c]=nxt.get(c,0)+p*alpha/2
            c=list(colors);c[u],c[v]=c[v],c[u];c=tuple(c)
            nxt[c]=nxt.get(c,0)+p*(1-alpha)
        states=nxt
    energy=sum(p*sum(v*v for v in Counter(c).values()) for c,p in states.items())
    assert energy-n==2*alpha*sum_disagree
    assert sum_disagree<=(n*n-n)/(2*alpha)
    return dict(check='voter_energy_identity',N=n,length=len(word),sum_disagree=str(sum_disagree),energy=str(energy),status='passed')


if __name__=='__main__':
    print(json.dumps(dict(check='environment',python=platform.python_version(),commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),command='python3 -B experiments/20261214-143553-fixed-word-coupling/verify_marked_forest.py',seed=None,dependencies='standard library only')),flush=True)
    for n in range(3,8):print(json.dumps(run(n),sort_keys=True),flush=True)
    for n in range(3,6):
        edges=list(itertools.combinations(range(n),2))
        for word in [[(0,1)]*(n*n),edges*2,[(0,i) for i in range(1,n)]*3]:
            print(json.dumps(voter(n,word),sort_keys=True),flush=True)
