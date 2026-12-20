"""Run three versions of the forest walk. Output is one-based."""
from random import Random,SystemRandom
from circuit import Board,Shapes,draw_card,draw_field,step
import json
import argparse


def refresh_one(b,rng):
    """Update an independent cell in expected logarithmic work."""
    if not rng.getrandbits(1):
        return None
    which=rng.getrandbits(2)
    if not which:
        b.front=draw_card(b.S.front,rng)
        return ('front',)
    group=b.groups[which-1]
    key,kind=group[rng.randrange(len(group))]
    b.cells[key]=draw_field(kind,rng)
    return key


def certified(b,rng):
    """Stop when every control has been independently refreshed."""
    if b.N==2 or b.m==0:
        return 0
    pending=set(b.cells)
    pending.add(('front',))
    steps=0
    while pending:
        pending.discard(refresh_one(b,rng))
        steps+=1
    return steps


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('N',type=int)
    parser.add_argument('m',type=int)
    parser.add_argument('--mode',choices=('board','word','exact'),default='exact')
    parser.add_argument('--steps',type=int,default=None)
    parser.add_argument('--seed',type=int,help='only for reproducible examples')
    args=parser.parse_args()
    n,m=args.N,args.m
    if n<2 or m<0 or m%2 or (args.steps is not None and args.steps<0):
        parser.error('N>=2, even m>=0 and steps>=0 required')
    if (args.mode=='exact')!=(args.steps is None):
        parser.error('use --steps only with --mode board or --mode word')
    rng=Random(args.seed) if args.seed is not None else SystemRandom()
    S=Shapes(n,m)
    b=Board(n,m,S)
    t=args.steps
    if args.mode=='exact':
        t=certified(b,rng)
        w=b.word()
    elif args.mode=='word':
        w=((0,1),)*m
        for _ in range(t):
            w=step(n,w,rng,S)
    else:
        for _ in range(t):
            b.step(rng)
        w=b.word()
    print(json.dumps(dict(mode=args.mode,steps=t,word=[(x+1,y+1) for x,y in w]),sort_keys=True))


if __name__=='__main__':
    main()
