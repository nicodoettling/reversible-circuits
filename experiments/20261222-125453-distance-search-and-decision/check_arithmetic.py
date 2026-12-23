"""Boolean arithmetic controls for the local deduction rules.
Only ordinary modular identities and intervals. No keys or security tests.
"""
from check import emit
from itertools import product


def intervals(p, b, m):
    assert 2*m*b < p//2
    checks = 0
    state = {0}
    for i in range(1, m+1):
        next_state = set()
        for x,t in product(state,range(-b,b+1)):
            y = (x+t)%p
            assert min(y,p-y) <= b*i
            next_state.add(y)
            checks += 1
        assert next_state == {j%p for j in range(-i*b,i*b+1)}
        state = next_state
    assert not state & {(x+p//2)%p for x in state}
    emit("interval closure", modulus=p, radius=b, steps=m,
         transitions=checks, terminal_size=len(state))


def arithmetic(p):
    rows = 0
    for a,b,c in product(range(1 << (p-1).bit_length()),repeat=3):
        assert (a*((b+c)%p))%p == ((a*b)%p+(a*c)%p)%p
        assert ((a+b)%p+c)%p == (a+(b+c)%p)%p
        rows+=1
    # At equality the two sets can intersect. This checks the strict inequality.
    left = {j%p for j in range(-((p//2+1)//2),(p//2+1)//2+1)}
    assert left & {(j+p//2)%p for j in left}
    emit("ring arithmetic", modulus=p, padded_inputs=rows,
         boundary="intersection when the separation is lost")


if __name__=="__main__":
    for p in (5,7,11,13,17,29,53):
        arithmetic(p)
        intervals(p,1,max(1,(p//2-1)//2)) if p>=7 else intervals(p,0,3)
        if p>=17:
            intervals(p,2,(p//2-1)//4)
