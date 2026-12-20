"""Conditional lifting, literal enumeration, observables, and actual transitions."""
from collections import Counter
import json
from random import Random
from circuit import lift,refresh,step,Shapes,Board,validate
from check_sampler import diagnostics,literal,SEEDS
from check_forests import the_profile


def tiny(n,m):
    S=Shapes(n,m)
    words=set(literal(n,m,False))
    assert S.total==len(words)
    rng=Random(71)
    before=Counter()
    after=Counter()
    changes=profiles=0
    for w in sorted(words):
        b=lift(n,w,rng,S,True)
        y=b.word()
        assert y==w and b.profile()==the_profile(n,w)
        before.update(diagnostics(n,w))
        after.update(diagnostics(n,y))
        if m and n>2:
            for kind in ('front','wire','time','branch'):
                refresh(b,kind,rng.randrange(b.Q if kind=='wire' else b.m),rng)
                y=b.word()
                assert y in words and b.profile()==the_profile(n,y)
                changes+=y!=w
                profiles+=the_profile(n,w)!=b.profile()
    assert before==after
    print(json.dumps(dict(n=n,m=m,words=len(words),observables=len(before),changed=changes,
                          other_profile=profiles,passed=True),sort_keys=True),flush=True)


def large(n,m,seed):
    S=Shapes(n,m)
    rng=Random(seed)
    w=((0,1),)*m
    seen=set()
    for _ in range(40):
        w=step(n,w,rng,S,True)
        validate(n,w)
        b=lift(n,w,rng,S,True)
        seen.add(b.profile())
    for i in range(512):
        b.step(rng)
        if i%16==0:
            validate(n,b.word(True))
    print(json.dumps(dict(n_bits=n.bit_length(),m=m,seed=seed,profiles=len(seen),steps=40,
                          cells=len(b.cells),passed=True),sort_keys=True),flush=True)


if __name__=='__main__':
    for n in (2,3,4):
        for m in range(7):
            if m%2:
                try:
                    Shapes(n,m)
                except ValueError:
                    continue
                raise AssertionError('odd word admitted')
            tiny(n,m)
    for n,m in [(6,12),(100,20),(2**256,8)]:
        for seed in SEEDS:
            large(n,m,seed)
