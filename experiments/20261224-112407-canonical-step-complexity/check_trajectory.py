"""Exact algebra of projection, time, and the score of the true middle."""
from fractions import Fraction as F
import itertools as it
import math
from check_selector import avg, heat, dot, log, mm
from check_fixedrecords import product, norm, mag, add


def tr(A):
    return tuple(zip(*A))


def shift():
    count=0
    for h in range(1,23):
        for r in range(1,21):
            def Newton(j,delta,coefficient):
                for i in range(delta+1):
                    co[j+i]+=coefficient*(-1)**i*math.comb(delta,i)
            co={k:0 for k in range(-h,r)}
            for i in range(r):
                Newton(0,i,math.comb(h+i-1,i))
            for a in range(h):
                Newton(a-h,r,math.comb(r+a-1,a))
            assert co[-h]==sum(map(abs,co.values()))==1
            assert sum(math.comb(r+a-1,a) for a in range(h))==math.comb(h+r-1,r)
            count+=1
    log(case="extrapolation",identities=count)


def test(layers,rec,s,b):
    n=len(rec)
    S=range(n)
    J=heat(rec)
    I=heat(list(S))
    K=avg([I,avg([heat(layer) for layer in layers])])
    T=2*s*b+1
    powers=[I]
    for _ in range(2*T):
        powers.append(mm(powers[-1],K))
    P=powers[T]
    C=lambda u:add(powers[u],powers[u+T],-1)
    E=mm(powers[s],add(I,J,-1))
    Q=[I]
    for _ in range(b):
        Q.append(mm(Q[-1],E))
    q=F(1,8)
    ex=F(sum(sum(row)>q for row in mag(E)),n)
    assert norm(Q[b])<=q**b+F(2)**(b+1)*ex
    assembled=mm(C(T-b*s),Q[b])
    top=norm(assembled)
    for i in range(b):
        inner=product(I,[tr(Q[b]),C(T-(i+b)*s),J,Q[i]])
        assembled=add(assembled,inner)
        assert norm(inner)<=2**i*2*norm(Q[b])
        for k in range(b):
            M=product(I,[tr(Q[k]),J,C(T-(i+k)*s),J,Q[i]])
            assembled=add(assembled,M)
    assert assembled==C(T)
    L=set(rec)
    f={(a,j):F((2*a+j+j*a)%4,3) for a,j in it.product(L,repeat=2)}
    m={(a,v):dot(P[v],[f[a,y] for y in rec]) for a in L for v in S}
    D={(a,v):F(0) for a in L for v in S}
    raw=station=var=moment=root=first=second=propagated=F(0)
    for x,v in it.product(S,repeat=2):
        a,c=rec[x],rec[v]
        w=P[x][v]/n
        gap=m[a,v]-m[a,x]
        D[a,v]+=w*gap
        moment+=w*gap**2
        root-=w*m[a,x]*gap
        for z in S:
            h=F((3*a+rec[z]+2)%7,7)
            g=F((3*a+z+1)%7,7)
            for u in S:
                raw+=w*J[v][z]*h*(P[v][u]-P[x][u])*f[a,rec[u]]
            var+=w*P[v][z]*(m[a,z]-m[a,v])**2
            first+=w*P[v][z]*(m[a,z]**2-m[a,v]**2)
            second+=2*w*P[v][z]*m[a,v]*(m[a,v]-m[a,z])
            stationary=w*P[v][z]*(m[a,z]-m[a,x])*g
            station+=stationary
            propagated+=w*P[v][z]*gap*g
    assert raw==sum(D[a,v]*J[v][z]*F((3*a+rec[z]+2)%7,7)
                    for a,v,z in it.product(L,S,S))
    assert var==first+second
    assert (station-propagated)**2<=var
    assert moment==root+sum(D[a,v]*m[a,v] for a,v in D)
    assert all(sum(abs(D[a,v]) for a in L)<=F(1,n) for v in S)
    log(case="signed law",states=n,commuting=mm(K,J)==mm(J,K),s=s,b=b,T=T,
        remainder=str(top),projection=str(raw),moment=str(moment),drift=str(var))


if __name__=="__main__":
    shift()
    for layers,r in [([[0,0,1,1],[0,1,1,2]],[0,1,2,2]),
                     ([[0,0,1],[0,1,1]],[0,0,1]),
                     ([[0,0,1],[0,1,1]],[0,0,0]),
                     ([[0,1,2]],[0,1,2])]:
        for s,b in ((1,1),(2,3),(3,4)):
            test(layers,r,s,b)
# Additional checks on actual positive Toffolis. All enumeration is deterministic.
def record(w,n):
    return [list(g for g in w if i in g) for i in range(n)]


def rename(w,p):
    return [(*sorted((p[a],p[b])),p[c]) for a,b,c in w]


def roles(w,n):
    r=record(w,n)
    if min(map(len,r))<n:
        return None
    profiles=[tuple(g[2]==i for g in row[:n]) for i,row in enumerate(r)]
    if len(set(profiles))!=n:
        return None
    return tuple(sorted(range(n),key=lambda j:profiles[j]))


def indices(w,n):
    U=roles(w,n)
    if U is None:
        return None
    y=rename(w,tuple(U.index(j) for j in range(n)))
    r=record(y,n)
    canonical=[]
    while any(r):
        first=min(row[0] for row in r if row and all(r[i][0]==row[0] for i in row[0]))
        canonical.append(first)
        for i in first:
            r[i].pop(0)
    slots={g:[j for j,h in enumerate(canonical) if g==h] for g in set(y)}
    v=[slots[g].pop(0) for g in y]
    assert [canonical[j] for j in v]==y and sorted(v)==list(range(len(w)))
    return tuple(v)


def orbit():
    n=6
    gates=[(*pair,t) for t in range(n) for pair in it.combinations(range(n),2)
           if t not in pair]
    assert roles([gates[0]]*25,n) is None
    assert roles([(0,1,2),(3,4,5)]*8,n) is None
    for a in range(1,60):
        w=[gates[(i**3+a*i+3*i*i)%len(gates)] for i in range(100)]
        z=indices(w,n)
        if z:
            break
    assert z is not None
    names=set()
    for p in it.permutations(range(n)):
        v=rename(w,p)
        names.add(roles(v,n))
        assert indices(v,n)==z
    assert len(names)==math.factorial(n)
    log(case="orbit",n=n,distinct_seeds=len(names),word_polynomial=a,length=len(w))


def windows():
    # Two equal pairs can always be replaced by any two equal pairs.
    n=6
    alphabet=[(0,1,2),(0,1,3),(3,4,5),(2,3,4)]
    checks=novel=overlap=0
    for half in it.product(alphabet,repeat=3):
        base=[x for g in half for x in (g,g)]
        for starts in it.product([0,2],repeat=2):
            for new in it.product(alphabet,repeat=2):
                direct=list(base)
                rows=record(base,n)
                table={j:base[j] for i in starts for j in range(i,i+4)}
                for i,g in zip(starts,new):
                    old=[table[j] for j in range(i,i+4)]
                    changed=[g]*4
                    H=[x for h in old+changed for x in h]
                    assert len(H)==24
                    for x in set(H):
                        cut=sum(x in h for h in base[:i])
                        cut+=sum((x in h)-(x in base[j]) for j,h in table.items() if j<i)
                        before=[h for h in old if x in h]
                        after=[h for h in changed if x in h]
                        novel+=int(not before and bool(after))
                        assert rows[x][cut:cut+len(before)]==before
                        rows[x][cut:cut+len(before)]=after
                    direct[i:i+4]=changed
                    assert record(direct,n)==rows
                    for j in range(i,i+4):
                        table[j]=g
                checks+=1
                overlap+=int(starts[0]!=starts[1])
    log(case="prefix counts",trials=checks,proper_overlap=overlap,new_wire=novel)


def parity():
    rows=0
    for q in range(8):
        N=2**q
        f=[(v**3+7*v+137)%31 for v in range(N)]
        signs=[[(-1)**((u&v).bit_count()) for v in range(N)] for u in range(N)]
        coeff=[dot(f,r) for r in signs]
        for x in range(N):
            assert dot(coeff,signs[x])==N*f[x]
            rows+=1
    log(case="parity",words=rows,max_bits=q)
    for n in (6,10,20,50):
        size=math.factorial(n)
        L=2*n+3
        kmax=math.isqrt(n)
        for k in range(kmax+1):
            # A scaled-down law with varying mask sizes.
            length=(2*L)**k
            den=(kmax+1)*length
            for i in (0,length//2,length-1):
                a=(k*length+i)*size
                c=(a+size+den-1)//den-(a+den-1)//den
                assert abs(c*den-size)<=den
        log(case="rounding",n=n,kmax=kmax)


if __name__=="__main__":
    orbit()
    windows()
    parity()
