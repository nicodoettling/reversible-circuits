"""Change the base cut by a second, reflected conjugation."""
from compose import w,check,first,central,source,rename,Script
from assemble import turn,pack
from proof_paths import rows,unpack
import proof_paths as pf
import sys
import pathlib

def main(folder,out):
    base=pathlib.Path(folder)
    jobs=list(rows(base/"relators.jsonl"))
    pieces=source(base/"macros.paths")
    p1=first(pieces,4)
    A,B,C,D,E=map(w,["120","031","140","021","342"])
    P=D+E+D
    Q=A+E+A
    p=rename(p1,[0,1,2,4,3,5])
    p=central(p,C+Q+B,B+Q+C)
    with (base/"shortened.paths").open() as f:
        for line in f:
            i,j,n,*nums=map(int,line.split())
            if i==43092 and j==1:
                orig=list(map(unpack,nums))
                break
    t=Script(B+C+P)
    t.use(orig)
    t.step(C+C+Q+B+C)
    t.use(p,1)
    t.step(C+B+Q)
    t=t.done(C+B+Q)
    check("cut three",t)
    n,r=jobs[41072-1]
    with open(out,"w") as f:
        for cut in range(5):
            q=turn(t,(cut-3+2)%5-2,r,cut)
            pf.check(q,n)
            print(41072,cut,n,*map(pack,q),file=f)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main(*sys.argv[1:])

