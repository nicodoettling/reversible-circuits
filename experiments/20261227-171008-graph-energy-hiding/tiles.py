"""Cross-check complete tiled recurrence outputs, using fixed test inputs."""
from heatcolumn import weights,orbitsetup,CASES,emit
from accelerated import column
from time import perf_counter
def test(case,N,terms,signed):
    E,e=CASES[case]
    M=N+8+max(sum(E,()))+len(E)
    P=272
    wt,_=weights(M**3,M-3,P)
    h,L,n,edge,diag=orbitsetup(case,N)
    wt=wt[:terms]
    y=h+L*(N//4-1)
    args=(L,h+L*(3*N//4-1)) if signed else ()
    def run(program):
        t=perf_counter()
        values=column(n,y,P,wt,edge,diag,'/tmp/srday/'+program,args)
        print(program,case,N,n,len(wt),round(perf_counter()-t,3),file=__import__('sys').stderr)
        return values
    v=run("serial")
    assert run("tiled")==v
    cross=sum(len({i//4096 for i in g})>1 for c,g in edge)
    assert cross
    emit(case=case,N=N,terms=len(wt),states=n,cross=cross,signed=signed,equal=True)
if __name__=="__main__":
    test(1,52,100000,False)
    test(3,60,363,True)
    test(5,112,182,False)
