"""Count parity-changing transitions in the exact frozen public encoder."""
import argparse
from collections import Counter
import json
from pathlib import Path
import random
import time

from attack import Encoder, HERE


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--n',type=int,required=True)
    parser.add_argument('--trials',type=int,default=32)
    args=parser.parse_args()
    enc=Encoder(args.n)
    started=time.perf_counter()
    with (HERE/f'diagnostics-n{args.n}.jsonl').open('w') as stream:
        for rep in range(args.trials):
            seed=90110000+1000*args.n+rep
            rng=random.Random(seed)
            programseed=rng.getrandbits(128)
            half=tuple(rng.randrange(enc.d) for _ in range(enc.m//2))
            word=list(half+half[::-1])
            counters=Counter()
            flips=[]
            initial_not=sum(len(enc.core.alphabet[g][1])==0 for g in word)
            for timeindex,step in enumerate(enc.program(programseed)):
                if step is None:
                    continue
                i,r,a=step
                old=tuple(word[i:i+r])
                fiber,ranks=enc.fiber(old)
                new=fiber[(ranks[old]+a)%len(fiber)]
                counts=Counter(old)+Counter(new)
                odd=[g for g,v in counts.items() if v%2]
                if old!=new:
                    counters['nontrivial']+=1
                if odd:
                    counters['parity_changes']+=1
                    counters[f'parity_changes_r{r}']+=1
                    counters['parity_flipped_coordinates']+=len(odd)
                    notflip=sum(len(enc.core.alphabet[g][1])==0 for g in odd)%2
                    counters['not_parity_changes']+=notflip
                    flips.append(dict(time=timeindex,i=i,r=r,old=list(old),new=list(new),odd=odd,notflip=notflip))
                word[i:i+r]=new
            assert enc.core.evaluate(word)==enc.core.identity
            rec=dict(seed=seed,program_seed=programseed,n=args.n,m=enc.m,T=enc.T,t=enc.t,b=enc.b,
                     initial_not=initial_not,final_features=enc.syntax(word),counters=dict(counters),flips=flips)
            stream.write(json.dumps(rec,separators=(',',':'))+'\n')
            stream.flush()
            if rep%8==7:
                print(json.dumps({'n':args.n,'trials':rep+1,'elapsed':time.perf_counter()-started}),flush=True)


if __name__=='__main__':
    main()
