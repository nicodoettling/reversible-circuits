"""Print independent identity words as JSON arrays of one-based pairs."""
import argparse
import json
from random import Random,SystemRandom
from compact import Compact


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('N',type=int)
    parser.add_argument('m',type=int)
    parser.add_argument('--count',type=int,default=1)
    parser.add_argument('--seed',type=int,help='deterministic test data only')
    a=parser.parse_args()
    if a.N<2 or a.m<0 or a.m%2 or a.count<1:
        parser.error('require N >= 2, m nonnegative and even, count positive')
    rng=SystemRandom() if a.seed is None else Random(a.seed)
    T=Compact(a.N,a.m)
    for _ in range(a.count):
        word=T.sample(rng)
        print(json.dumps([(x+1,y+1) for x,y in word]))


if __name__=='__main__':
    main()
