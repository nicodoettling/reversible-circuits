from inputs import w,core
from compact import T
from regions import symmetric_start
from normalize import conjugate
a=T(3,4,5);b=T(3,5,4);f=T(12,13,14)
u=(a,b,a,f);v=(b,a,b,f)
p=tuple(T(1,2+j,3+j) for j in range(7))
if __name__=='__main__':
    mixed=conjugate(p,u,(),v,core)
    for i,x in enumerate((u,v)):
        y=symmetric_start(mixed,w,i)
        assert y==symmetric_start(conjugate(p,x,(),x,core),w,0)
        assert len(y)==26
        print(' '.join(str(i) for t in y for i in t))
