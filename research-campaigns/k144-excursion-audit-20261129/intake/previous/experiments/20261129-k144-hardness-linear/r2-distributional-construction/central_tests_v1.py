"""Polynomial observable on canonical central geodesics; no subgroup membership oracle."""
import carry_bank_v1 as bank
import multiscale_v1 as multi

am=multi.am


def central_prefixes(space,y):
    prefix=()
    yield prefix
    for c,d in y:
        rep=space.reps[space.trans[c]]
        body=tuple(am.lit.ID[h,*am.hx.ROOTS[x],"B"] for h,w in enumerate(d) for x in w)
        prefix+=rep+body+rep[::-1]
        yield prefix


def panel(s,k,h):
    x=(am.lit.ID[h,0,2,"B"],)
    return tuple(am.cos.apply_point(s,x,bank.point(s,k,z)) for z in range(1<<k))


def signature(s,w,points):
    return tuple(am.cos.apply_point(s,w,p) for p in points)


class Test:
    def __init__(self,space,words,points):
        self.space,self.points=space,points
        reps=set()
        for w in words:
            for u in (w,w[::-1]):
                reps.update(central_prefixes(space,space.value(u)[0]))
        reps.add(())
        self.pool={signature(space.s,r+j,points) for r in reps for j in space.reps}

    def bad(self,y):
        s=self.space.s
        return sum(any(signature(s,r+j,self.points) not in self.pool for j in self.space.reps)
                   for r in central_prefixes(self.space,y))

    def cone_bad(self,y,axis=3):
        s=self.space.s
        p=[1]*6
        # x=e02(B) changes target row 15 from source row 16 in block 2.
        p[axis]=1<<s
        q=p.copy()
        q[axis]^=1<<(2*s+16)
        def forbidden(r):
            if signature(s,r,self.points) in self.pool:
                return False
            a,b=(am.cos.apply_point(s,r,t)[axis] for t in (tuple(p),tuple(q)))
            return ((a^b)>>15)&1
        return sum(any(forbidden(r+j) for j in self.space.reps)
                   for r in central_prefixes(self.space,y))
