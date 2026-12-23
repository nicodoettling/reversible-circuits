"""Exact alignment and switch-key identities, independent of walk security."""
from fractions import Fraction as Q
from itertools import product
from check_prefix import emit
from check_pairs import act


def shift_test():
    windows = swaps = crossings = 0
    q = 6

    def slide(v, j, step):
        nonlocal swaps
        target = j+2 if step == 1 else j-1
        assert v[j:j+2] == [q]*2
        a = v[target]
        v[j:j+2] = [a]*2
        v[j+step:j+step+2] = [q]*2
        assert v[j:j+2] == [a, q] if step == 1 else v[j-1:j+2] == [q,q,a]
        swaps += 1

    # Zero-based positions. Width 25 is 1 mod 4, as is the production length.
    for n in (25,29,33,37,41):
        for start in range(n-19):
            for target in product(range(2),repeat=4):
                v = [q]*8 + list(target) + [q]*8
                offset = 8
                k = (-start-offset)%4
                for _ in range(k):
                    for j in reversed(range(offset,offset+4)):
                        assert v[j+1] == q
                        old = v[:]
                        if (j+start)%4 != 3:
                            assert j+start+1 < n-1
                            v[j:j+2] = v[j:j+2][::-1]
                        else:
                            crossings += 1
                            assert v[-2:] == [q,q] and 18 >= j+2
                            for pos in range(18,j,-1):
                                slide(v,pos,-1)
                            assert (j+2+start)%4 == 1
                            assert v[j+2:j+4] == old[j:j+2]
                            assert j+3+start < n-1
                            v[j+2:j+4] = v[j+2:j+4][::-1]
                            for pos in range(j,18):
                                slide(v,pos,1)
                        assert v == old[:j]+old[j:j+2][::-1]+old[j+2:]
                    offset += 1
                assert (offset + start)%4 == 0
                assert v == [q]*offset + list(target) + [q]*(16-offset)
                windows += 1
    emit("alignment", frames=windows, crossing_swaps=crossings, slides=swaps)


def key():
    n=6
    full = tuple(sum(((x>>i)&1)<<x for x in range(1<<n)) for i in range(n))
    g,h = (0,1,2),(3,4,5)
    gamma = (g,h)
    assert act(full,gamma+gamma) == full
    toggled = act(full,gamma)
    count = sum(any(((toggled[i]^full[i])>>x)&1 for i in range(n)) for x in range(1<<n))
    assert count == 7*(1<<(n-4))
    pool=(g,h,(1,3,5),(2,5,4),(1,4,3))
    checks = boundary = 0
    for A,B,R,J in product(pool,repeat=4):
        for last in (False,True):
            D = A,B,J
            E = () if last else (R,J,A)
            prefix = B,R,J,A
            terminal = J,R,B,A
            fields=[(D+(a,), (a,)+E) for a in (g,h)]
            (f0,l0),(f1,l1)=fields
            assert act(full,f0+gamma) == act(full,f1)
            assert act(full,gamma+l0) == act(full,l1)
            assert act(full,f0+l0) == act(full,f1+l1)
            for r,b in product(range(2), repeat=2):
                base = (prefix+fields[r][0])[::-1]+terminal
                patch = (prefix+fields[r^b][0])[::-1]+terminal
                assert act(full,patch) == act(full,gamma*b+base)
                assert act(full,patch[::-1]+patch) == full
                checks += 1
                boundary += last
    emit("prefix keys", width=n, physical_inputs=1<<n, moved=count,
         identities=checks, terminal_boundary=boundary)


def gap():
    trials = 0
    for i,j in product(range(9),repeat=2):
        laws = [[Q(x,8),1-Q(x,8)] for x in (i,j)]
        best = Q(0)
        for test in product((0,1),repeat=4):
            cut = [sum((laws[0][w]-laws[1][w])*test[2*t+w] for w in range(2))
                   for t in range(2)]
            patch = [sum(laws[r][w]*test[2*(r^b)+w]/2
                         for r,w in product(range(2),repeat=2)) for b in range(2)]
            assert patch[0]-patch[1] == (cut[0]-cut[1])/2
            best = max(best,abs(patch[0]-patch[1]))
            trials += 1
        assert best == abs(Q(i-j,8))
    emit("switch comparison", tests=trials, conditional_laws=81)


if __name__ == "__main__":
    shift_test()
    key()
    gap()
