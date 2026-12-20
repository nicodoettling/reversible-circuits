from compact import T,repaired
from normalize import conjugate
w=tuple(range(1,26));t=9
a=T(3,4,5);c=T(6,5,t);e=T(3,4,8);d=T(6,8,t);f=T(10,11,3)
u=(a,c)*2;v=(e,d)*2
core=(T(7,2,1),T(7,1,0))*2
p=(T(1,9,2),T(1,12,13),T(1,13,14),T(1,14,15),f,a,f)
if __name__=='__main__':
    for x,y in ((u,u),(u,v),(v,v)):
        b=repaired(conjugate(p,x,(),y,core),w)
        assert len(b)==26
        print(' '.join(str(i) for t in b for i in t))
