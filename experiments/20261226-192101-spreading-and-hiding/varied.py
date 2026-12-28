"""Vary restricted generating alphabets without treating unsuccessful searches as evidence."""
import json
import sys
import subprocess
from pathlib import Path
import collections
from proof_paths import rows,unpack,check
from classify import words

def main(folder,previous,targets):
    root=Path(folder)
    relators=root/"relators.jsonl"
    jobs=list(rows(relators))
    queries=set(tuple(map(int,l.split())) for l in open(targets))
    with open(previous) as f:
        for l in f:
            a,b,c,*p=map(int,l.split())
            if p:queries.discard((a,b,c))
    names=["core","three","side4","side3","wide4","wide3","cross4","cross3","top","old"]
    for name in names:
        if not queries:break
        cap=2500000
        cmd=[str(root/"packed5"),str(relators),str(cap),"11","2",str(root/(name+".letters"))]
        out=root/(name+".paths")
        log=root/(name+".log")
        text="".join("%d %d %d\n"%q for q in sorted(queries))
        with open(out,"w") as f,open(log,"w") as g:
            subprocess.run(cmd,input=text,text=True,stdout=f,stderr=g,check=True)
        stats=[]
        attempts=0
        for line in out.read_text().splitlines():
            i,c,w,*p=map(int,line.split())
            attempts+=1
            if p:
                path=list(map(unpack,p))
                assert (path[0],path[-1])==words(jobs[i-1][1],c)
                size,drop=check(path,w)
                stats.append((i,c,size,drop))
                queries.remove((i,c,w))
        print(json.dumps(dict(alphabet=name,policy=2,budget=cap,attempted=attempts,solved=stats,unresolved=len(queries))),flush=True)
    (root/"still").write_text("".join("%d %d %d\n"%q for q in sorted(queries)))
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    main(*sys.argv[1:])
