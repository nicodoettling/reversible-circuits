"""Positive-certificate probes on small alphabets with one extra control or target."""
from pathlib import Path
import itertools
import json
import subprocess
import sys
import proof_paths as pf
from classify import words

def tostr(i):
    return "".join(map(str,pf.gates[i]))
def run(root,queries,alphabet,limit,depth,method,label,jobs,normalize):
    abc=root/(label+".alphabet")
    assert len(alphabet)<=30
    abc.write_text(" ".join(sorted(alphabet))+"\n")
    file="all.jsonl" if normalize else "relators.jsonl"
    name="longnorm" if normalize else "long5"
    cmd=[str(root/name),str(root/file),str(limit),str(depth),str(method),str(abc)]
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
            assert all(pf.truth(t)==pf.truth(path[0]) for t in path)
            peak=max(map(len,path))
            if all(len(t)%2 for t in path):
                size,drop=pf.check(path,w)
            else:
                size=drop=-1
            stats.append((i,c,peak,size,drop))
    print(json.dumps(dict(name=label,letters=len(alphabet),attempted=count,cap=limit,slots=depth,
                          method=method,odd=normalize,candidates=stats)),flush=True)
    return {(i,c) for i,c,*_ in stats}
def main(root,mode):
    root=Path(root)
    jobs=list(pf.rows(root/"relators.jsonl"))
    cyclic=[14677,24946,37912,37945,41072,43092,46751]
    todo=[(i,c) for i,c,n in [tuple(map(int,l.split())) for l in (root/"remaining").read_text().splitlines()] if i in cyclic]
    def pick(f):
        return {tostr(k) for k,(a,b,t) in enumerate(pf.gates[1:],1) if max(a,b,t)<6 and f(a,b,t)}
    def fam(k):
        return set((root/(k+".letters")).read_text().split())
    core=fam("core")
    all5=fam("old")
    req=set(tostr(x) for i in cyclic for x in jobs[i-1][1])
    def trial(L,alphabet,c=3000000,s=13,m=6,q=None,odd=True):
        nonlocal todo
        if not todo:return
        hits=run(root,todo if q is None else q,alphabet,c,s,m,mode+L,jobs,odd)
        todo=[x for x in todo if x not in hits]
    if mode=="narrow":
        for tag,h in [("basic",set()),("targets",{"230","240","341","241"}),
                      ("third",{"032","132","042","142"}),
                      ("fresh",{"015","045","145","245","150","450","451","452"})]:
            trial(tag,req|h)
        trial("core",core|req,c=4500000)
        trial("helper",fam("cross4"),c=4500000)
    elif mode=="new":
        for z in ("cross4","cross3","top"):
            trial(z,fam(z),c=3300000,s=11,m=2)
    elif mode=="special":
        for i in [14677,37912,41072,43092,46751]:
            A={tostr(x) for x in jobs[i-1][1]}
            R=[x for x in todo if x[0]==i]
            for fixed in (4,3):
                other=7-fixed
                def use(a,b,t):
                    u={a,b}
                    return (t in (0,1,2,5) and
                      ((fixed in u) or (other in u and max(u)<=4) or (t==5 and a==0)))
                part=pick(use)
                trial("%d_%d"%(i,fixed),A|part,c=3500000,s=13,m=2,q=[x for x in R if x in todo])
    else:raise ValueError(mode)
if __name__=="__main__":
    if not __debug__:raise ValueError("Enable assertions")
    main(*sys.argv[1:])

