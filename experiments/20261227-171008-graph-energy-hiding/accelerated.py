"""Bit-exact driver for the long column recurrence. No external arithmetic packages."""
from array import array
from subprocess import run
from pathlib import Path
import sys
exe=Path("/tmp/srday/fixed")

def column(n,y,P,wt,edge,diag,program=exe,args=()):
    assert sys.byteorder=='little' and array("I").itemsize==4
    g=array("I")
    for c,group in edge:
        g.append(len(group))
        g.append(c)
        g.extend(group)
    header=array("I",[n,len(wt)-1,y,P,len(g)])
    src=header.tobytes()+b"".join(v.to_bytes(40,'little') for v in wt)+array("I",diag).tobytes()+g.tobytes()
    data=run([str(program),*map(str,args)],input=src,capture_output=False,stdout=-1,check=True).stdout
    assert len(data)==80*n
    return [int.from_bytes(data[i:i+80],"little",signed=True) for i in range(0,len(data),80)]

def check(c,N,P,cutoff):
    from heatcolumn import orbitsetup,weights,apply,CASES,emit
    E,e=CASES[c]
    M=N+8+max(sum(E,()))+len(E)
    h,L,n,edge,diag=orbitsetup(c,N)
    wt,width=weights(M**3,M-3,P)
    if cutoff>0:wt=wt[:cutoff]
    y=n-L;v=[0]*n;old=None;v[y]=1<<P
    b=[0]*n;neg=0
    for i,w in enumerate(wt):
        neg+=sum(x<0 for x in v)
        b=[a+w*x for a,x in zip(b,v)]
        v,old=apply(v,old,edge,diag,11 if old is None else 10),v
    a=column(n,y,P,wt,edge,diag)
    assert a==b
    emit(test="fixed",case=c,N=N,M=M,states=n,bits=P,terms=len(wt),negative=neg,equal=True)

if __name__=="__main__":
    for c,N,P,m in [(0,8,90,0),(0,17,192,0),(0,29,272,0),(1,12,272,211),(3,12,272,120)]:
        check(c,N,P,m)
