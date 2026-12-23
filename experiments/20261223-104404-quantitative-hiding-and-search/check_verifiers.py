"""Exact finite action and phase identities for promised unique verifiers."""
from collections import Counter
from itertools import product
from check_prefix import emit


def parity(x):
    return x.bit_count()&1


def semantics(u):
    k=u+2
    checks=0
    for secret in range(1<<u):
        for r in range(1<<u):
            ones=Counter()
            for b in (0,1):
                c=parity(r&secret)^b
                # The last two variables contain an internal gate and padding.
                witnesses=[x|(parity(x)<<u) for x in range(1<<u)
                           if x==secret and parity(r&x)==c]
                for a in range(1<<k):
                    shifted=tuple(x^a for x in witnesses)
                    assert len(shifted)==1-b
                    if shifted:
                        ones[shifted[0]]+=1
                    # Evaluate the equality label over all guards and targets.
                    moved=0
                    for x,guard,src,tgt in product(range(1<<k),range(2),range(2),range(2)):
                        unmask=x^a
                        low=unmask% (1<<u)
                        ok=(low==secret and parity(r&low)==c and unmask>>u==parity(low))
                        answer=tgt^(guard&src&ok)
                        assert answer==(tgt^(guard&src&(x in shifted)))
                        moved+=tgt!=answer
                        checks+=1
                    assert moved==2*(1-b)
            assert len(ones)==1<<k and set(ones.values())=={1}
    emit("all masks, addresses, witnesses and guards",u=u,k=k,tests=checks)


def phase():
    for u in (1,2,3):
        N=1<<u
        total=0
        for p in product((0,1),repeat=2*N):
            energy=0
            for s in range(N):
                real=sum(p[2*r+parity(r&s)] for r in range(N))
                other=sum(p[2*r+(parity(r&s)^1)] for r in range(N))
                amplitude=sum((-1)**(parity(r&s)^c)*(1-2*p[2*r+c])
                              for r,c in product(range(N),range(2)))
                assert amplitude==-2*(real-other)
                energy+=amplitude**2
            assert energy<=(2*N)**2
            total+=1
        emit("all Boolean phase responses",u=u,tests=total,coefficients=N*total)


if __name__=="__main__":
    for u in (1,2,3):
        semantics(u)
    phase()
