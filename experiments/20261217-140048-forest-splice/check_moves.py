"""Exact examples and checks of individual refreshes."""
from random import Random
from fractions import Fraction
import json
from circuit import Board,Shapes,validate
from walk import certified
from check_forests import the_profile
from check_sampler import SEEDS


class Tape:
    def __init__(self,*draws):
        self.items=iter(draws)

    def getrandbits(self,k):
        d=next(self.items)
        assert 0<=d<1<<k
        return d


def example():
    b=Board(6,6)
    b.set_orders(range(6),[0,3,1,4,2,5])
    b.front=b.S.front.first[3,6]
    w=b.word(True)
    assert w==((0,1),(2,3),(4,5))*2
    before=b.cells.copy()
    b.step(Tape(1,0,3,2))
    x=b.word(True)
    assert b.cells==before and b.profile()==(0,4)
    assert x==((0,1),(1,2),(1,3),(0,1),(2,3),(0,3))
    # Now change only how the three nonroot wires are partitioned.
    key=('choice',1,'tagged',3,6)
    col=next(j for j,(k,rule) in enumerate(b.groups[2]) if k==key)
    b.step(Tape(1,3,col,3,4))
    y=b.word(True)
    assert y==((0,1),(1,2),(2,3),(1,3),(0,1),(2,3))
    assert [k for k in before if b.cells[k]!=before[k]]==[key]
    print(json.dumps(dict(words=[w,x,y],choice=key,exit_ordinary=str(Fraction(48015,8*72315)),
                          projected_four=str(Fraction(43200,8*72315)),
                          four_min_cards=min(row.count((0,4)) for row in b.S.front.rows)),
                     sort_keys=True))


if __name__=='__main__':
    example()
    for n,m in [(3,4),(4,4),(4,6),(6,6),(100,20)]:
        T=Shapes(n,m)
        for seed in SEEDS:
            b=Board(n,m,T)
            t=certified(b,Random(seed))
            word=b.word(True)
            validate(n,word)
            assert b.profile()==the_profile(n,word)
            print(json.dumps(dict(n=n,m=m,seed=seed,controls=len(b.cells)+1,
                                  steps=t,profile=b.profile(),passed=True),sort_keys=True))
