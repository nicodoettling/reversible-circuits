"""Exact checks for the sparse comparison. Toy channels need not be walks."""
from check_prefix import emit, subsets
from fractions import Fraction as Q
from itertools import product

def mean(xs):
    a = list(xs)
    return sum(a, Q())/len(a)

def check(dims):
    x = list(product(*(range(d) for d in dims)))
    m, n = len(dims), len(x)
    sets = list(subsets(range(m)))
    rep = {(a,s): [b for b in x if all(a[i]==b[i] for i in s)]
           for a,s in product(x,sets)}
    def avg(f, s):
        return {a: mean(f[b] for b in rep[a,s]) for a in x}

    def projection(f, s):
        av = {t:avg(f,t) for t in subsets(s)}
        return {a: sum((-1)**len(s-t)*z[a] for t,z in av.items()) for a in x}

    def inner(f,g):
        return mean(f[a]*g[a] for a in x)

    rho = Q(3,4)
    def noise(f):
        mix = [(rho**len(s)*(1-rho)**(m-len(s)), avg(f,s)) for s in sets]
        return {a:sum(w*g[a] for w,g in mix) for a in x}

    parity = mixed = squares = 0
    for func in range(6):
        f = {a:Q(((i+1)*(i+1+func)+func)%7, 6) for i,a in enumerate(x)}
        p = {s:projection(f,s) for s in sets}
        assert all(sum(p[s][a] for s in sets)==f[a] for a in x)
        assert all(not inner(p[s],p[t]) for s,t in product(sets,repeat=2) if s!=t)
        nf = noise(f)
        assert all(sum(rho**len(s)*p[s][a] for s in sets)==nf[a] for a in x)

        # A likelihood on the product space, at one fixed observation.
        density = {a:Q(1+(2*i+func)%9) for i,a in enumerate(x)}
        z = mean(density.values())
        density = {a:w/z for a,w in density.items()}
        for s in sets[1:]:
            g = avg(f,s)
            # Condition on which candidate is the genuine one. The other
            # one is independent, so this gives every sign of the parity.
            signed = 0
            for flip in subsets(s):
                fresh = avg(g, frozenset(range(m))-flip)
                signed += (-1)**len(flip)*inner(density,fresh)
            assert signed == inner(density,p[s])
            parity += 1

        # A dominated smoothed part plus a genuine independent remainder.
        cut = {a:(d if d<=Q(3,2) else 0) for a,d in density.items()}
        sm = noise(cut)
        raw = noise(density)
        theta = Q(6,7)
        true = {a:theta*raw[a]+(1-theta)*(n if a==x[-1] else 0) for a in x}
        light = {a:theta*sm[a] for a in x}
        residual = {a:true[a]-light[a] for a in x}
        assert min(residual.values()) >= 0
        for k in range(m+1):
            h = {a:sum(p[s][a] for s in sets if len(s)<=k) for a in x}
            rem = {a:f[a]-h[a] for a in x}
            assert inner(h,h)<=1 and mean(h.values())==mean(f.values())
            assert inner(light,rem)**2 <= rho**(2*k+2)*inner(cut,cut)
            assert inner(h,residual)**2 <= mean(residual.values())*inner(true,{a:h[a]**2 for a in x})
            mixed += 1
            L = sum(2**len(s) for s in sets if len(s)<=k)
            delta = max(mean(abs(v-1) for v in avg(true,s).values())/2
                        for s in sets if len(s)<=2*k)
            assert abs(inner(true,h)-mean(h.values())) <= L*delta
            assert inner(true,{a:h[a]**2 for a in x}) <= 1+L*L*delta
            squares += 1
    emit("Sparse averages, projections, parity signs, and positive trimming",
         class_sizes=dims, parity_identities=parity, spectral_estimates=mixed,
         first_and_second_moments=squares)

def guessing():
    cases = 0
    for k in range(1,5):
        d = range(2**k)
        for mask in range(1,2**k):
            for guess in range(2):
                answers = [a for a in d if (a&mask).bit_count()%2==guess]
                for b in d:
                    c = int((b&mask).bit_count()%2==guess)
                    assert Q(int(b in answers),len(answers)) == Q(2*c,2**k)
                    cases += 1
    emit("Exact vector completion from one parity", cases=cases, maximum_length=4)

if __name__ == "__main__":
    for d in [(1,), (2,2), (1,2,3), (2,3,2), (2,2,2,2)]:
        check(d)
    guessing()
