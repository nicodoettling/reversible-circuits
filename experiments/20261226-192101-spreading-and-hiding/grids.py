"""Longer, restricted proof searches. Every claimed path needs a separate replay."""
import itertools
import json
import pathlib
import subprocess
import sys
import proof_paths as pf
from classify import words,trace
from assemble import readpaths

def run(root,queries,letters,cap,depth,method,label,jobs):
    abc=root/(label+".alphabet")
    assert len(letters)<=30
    abc.write_text(" ".join(sorted(letters))+"\n")
    cmd=[str(root/"long5"),str(root/"relators.jsonl"),str(cap),str(depth),str(method),str(abc)]
    log=root/(label+".log")
    out=root/(label+".paths")
    with log.open("w") as f,out.open("w") as g:
        subprocess.run(cmd,text=True,input="".join("%d %d 5\n"%x for x in queries),stdout=g,stderr=f,check=True)
    stats=[]
    count=0
    for line in out.read_text().splitlines():
        i,c,w,*nums=map(int,line.split())
        count+=1
        if nums:
            path=list(map(pf.unpack,nums))
            assert (path[0],path[-1])==words(jobs[i-1][1],c)
            size,drop=pf.check(path,w)
            stats.append((i,c,pf.slots,size,drop))
    print(json.dumps(dict(name=label,letters=len(letters),attempted=count,cap=cap,slots=depth,
                          method=method,solved=stats)),flush=True)
    return {(i,c) for i,c,*_ in stats}
def desc(g):
    return "".join(map(str,pf.gates[g]))
def main(folder,mode):
    root=pathlib.Path(folder)
    jobs=list(pf.rows(root/"relators.jsonl"))
    cyclic=[14677,24946,37912,37945,41072,43092,46751]
    todo=[(i,c) for i,c,n in [tuple(map(int,l.split())) for l in (root/"remaining").read_text().splitlines()] if i in cyclic]
    def pick(f):
        return {desc(k) for k,(a,b,t) in enumerate(pf.gates[1:],1) if max(a,b,t)<6 and f(a,b,t)}
    def fam(k):
        return set((root/(k+".letters")).read_text().split())
    core=fam("core")
    edge=fam("old")
    wc=pick(lambda a,b,t:max(a,b,t)<5 and t!=4)
    wc2=pick(lambda a,b,t:max(a,b,t)<5 and t!=3)
    plain=pick(lambda a,b,t:max(a,b,t)<5 and t<3 and min(a,b)<3)
    def trial(L,alphabet,c=1600000,s=13,m=6,q=None):
        nonlocal todo
        if not todo:return
        hits=run(root,todo if q is None else q,alphabet,c,s,m,mode+L,jobs)
        todo=[x for x in todo if x not in hits]
    if mode=="small":
        trial("core",core)
        trial("wc",wc)
        trial("wc2",wc2)
        trial("full",edge,c=2500000)
    elif mode=="helper":
        trial("f4",fam("cross4"),s=13,m=2)
        trial("f3",fam("cross3"),s=13,m=2)
        trial("t04",core|{"015","045","145","150","241","245","450","451","452","341"})
        trial("t34",core|{"035","045","135","145","235","245","345","350","351","352","451","452"})
    elif mode=="deeper":
        for name,alphabet in [("core",core),("wc",wc),("full",edge),("cross4",fam("cross4"))]:
            trial(name,alphabet,c=2000000,s=15,m=5)
    else:
        raise ValueError(mode)

if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main(*sys.argv[1:])

