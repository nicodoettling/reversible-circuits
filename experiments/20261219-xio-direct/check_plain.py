"""Q18 counter and public-offset identities, not a primitive instantiation."""

from itertools import product
import json


def centered(z, q):
    return (z + q//2) % q - q//2


def counters():
    checked = wraps = high = 0
    for l in range(1, 5):
        c = 1 << (5*l+2)
        q = 2*c*c
        for j in [0, 3*l, 5*l+3]:
            step = 1 << j
            for a, err, th in product(range(1 << l), (-2, -1, 0, 1, 2),
                                      (-3, 0, 5)):
                mu = [step << r for r in range(l)]
                bits = [(a >> r) & 1 for r in range(l)]
                nxt = [((a+1) >> r) & 1 for r in range(l)]
                change = [b-x for b, x in zip(nxt, bits)]
                rho = [r*r-5 for r in range(l)]
                u = [3*r-1 for r in range(l)]
                h = [8-r for r in range(l)]
                A = 13
                b = (A*th + c + err) % q
                theta = [(v*th+t) % q for v, t in zip(mu, rho)]
                up = [(x-y*z) % q for x, y, z in zip(u, change, theta)]
                y = [(v*b+A*p+f) % q for v, p, f in zip(mu, rho, h)]
                for r in range(l):
                    shift = centered(mu[r]*(c+err), q)
                    if step == 2*c:
                        assert shift == mu[r]*err
                        high += 1
                    else:
                        assert shift == mu[r]*(c+err)
                    e_star = h[r]+shift
                    assert (theta[r] - mu[r]*th) % q == rho[r] % q
                    assert (A*theta[r]+e_star) % q == y[r]
                    assert e_star-shift == h[r]
                    assert (A*(up[r]-u[r])+change[r]*y[r]
                            - change[r]*e_star) % q == 0

                def emit(x, t, flags, keys):
                    d = (t-sum(v*a for v, a in zip(mu, flags))) % q
                    x0 = (x-sum(k+a*p for k, a, p in zip(keys, flags, rho))) % q
                    value = A*x0 + b*d + sum(A*k+a*w for k, a, w
                                              in zip(keys, flags, y))
                    assert (value-A*x-b*t-sum(a*f for a, f in zip(flags, h))) % q == 0
                    return d, x0

                res = emit(21, 17, bits, u)
                rp = emit(21-step*th, 17+step, nxt, up)
                if a+1 == 1 << l:
                    wraps += 1
                    assert (rp[0]-res[0]) % q == step*(1 << l) % q
                    assert (rp[1]-res[1]) % q == -step*(1 << l)*th % q
                else:
                    checked += 1
                    assert res == rp
    return dict(increments=checked, wraps=wraps, high_shifts=high)


def shared_counters():
    cases = residues = 0
    for l in range(1, 5):
        for width, start in [(4*l, j) for j in range(3*l+1)] + [(l, 0)]:
            size = 1 << width
            flips = wraps = 0
            for value in range(size):
                shifted = (value + (1 << start)) % size
                diff = shifted ^ value
                assert diff % (1 << start) == 0
                wraps += shifted < value
                flips += diff.bit_count()
                cases += 1
            assert wraps == 1 << start
            assert (wraps << l) <= size
            assert flips < 2 * size
    for q in (4, 8, 16, 32):
        for J in (2, 4, 8, 16):
            for mu in (1, 2, 4, 8, 16):
                if q % mu or J % mu:
                    continue
                hist = [0]*q
                for b in range(q):
                    for h in range(-J//2, J//2):
                        hist[(mu*b+h) % q] += 1
                assert hist == [J]*q
                residues += 1
    return dict(shared_increments=cases, uniform_histograms=residues)


def translations():
    # Keep both the public value and its signed box offset in this toy check.
    checks = 0
    for width in (2, 4, 8, 16):
        for shift in range(-width-2, width+3):
            box = range(-width//2, width//2)
            fields = {((11+x) % 512, x) for x in box}
            translated = {((11+x-shift) % 512, x-shift) for x in box}
            assert len(fields-translated) == min(width, abs(shift))
            checks += 1
    return checks


if __name__ == "__main__":
    print(json.dumps({**counters(), **shared_counters(),
                      "joint_translations": translations()}, indent=2))
