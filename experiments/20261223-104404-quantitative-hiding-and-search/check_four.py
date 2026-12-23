"""Exact local transfer and evolving-reference bounds."""
from check_prefix import emit
from check_stationarity import S,I,K,w,A,apply,avg,sub,square,rowmul,mul
from fractions import Fraction as Q
from itertools import product,combinations


def variance():
    law=I
    checks=tel=0
    history=[]
    for t in range(7):
        history.append(mul(law,A))
        law=mul(law,K)
    for x in S:
        for z in range(0,256,7):
            h=[Q(1 if (z>>i)&1 else -1) for i in S]
            h[(x+z)%8]=0
            prev=avg(history[6][x],square(h))
            errors=0
            norms=0
            for t in reversed(range(6)):
                v=history[t][x]
                vk=rowmul(v,K)
                nxt=history[t+1][x]
                step=apply(K,h)
                proj=sub(step,apply(A,step))
                ej=avg(v,square(proj))
                loss=avg(v,sub(apply(K,square(h)),square(step)))
                assert 8*w*loss>=ej
                err=avg(sub(vk,nxt),square(h))
                assert avg(v,square(step))+ej/(8*w)<=avg(nxt,square(h))+err
                errors+=err
                norms+=ej
                assert avg(v,square(step))+norms/(8*w)<=prev+errors
                h=step
                checks+=1
            tel+=1
    emit("Output-side projection and moving reference, exact rational errors",
         times=6,checks=checks,telescopes=tel)


# Four independent representatives with heterogeneous sizes, and one coarse
# color. The extra local heat bath updates the color and two neighbors.
sizes=(2,2,3,2)
Omega=list(product(range(2),*(range(b) for b in sizes)))
coord=tuple(range(4))
pairs=[(0,1),(1,2),(2,3)]
J=[()]+[(i,) for i in coord]+pairs


def average(fn,key):
    vals={}
    for x in Omega:
        bucket=vals.setdefault(key(x),[])
        bucket.append(fn[x])
    means={k:sum(v)/Q(len(v)) for k,v in vals.items()}
    return {x:means[key(x)] for x in Omega}


def layer(f,S=()):
    return average(f,lambda x:(x[0],*(x[j+1] for j in S)))


def project(f,S):
    out={x:0 for x in Omega}
    for l in range(1+len(S)):
        for t in combinations(S,l):
            a=layer(f,t)
            for x in Omega:
                out[x]+=(-1)**(len(S)-l)*a[x]
    return out


def cross(f,t):
    return average(f,lambda x:(x[0]+sum(x[j+1] for j in t),
                       *(x[j+1] for j in coord if j not in t)))


def support():
    checks=four=0
    for target in Omega:
        f={x:Q(x==target) for x in Omega}
        comps={s:project(f,s) for s in J}
        p={x:sum(g[x] for g in comps.values()) for x in Omega}
        for t in pairs:
            assert layer(cross(f,t))==layer(cross(p,t))
            assert layer(f)==layer(p)
            for s,g in comps.items():
                y=cross(g,t)
                assert y==layer(y,set(s)|set(t))
                four+=len(set(s)|set(t))==4
                checks+=1
    emit("Local projection on every literal test and crossing",
         states=len(Omega),checks=checks,disjoint_pairs=four)


def parity():
    controls=ties=0
    # In each coordinate use an independent uniform fresh value instead of
    # the marked choice whenever the bit is one. Actual and fresh may tie.
    for a in range(1,5):
        S=tuple(range(a))
        f={x:Q((sum((i+1)*v for i,v in enumerate(x))%5)**2,16) for x in Omega}
        f=layer(f,S)
        proj=project(f,S)
        for x in Omega:
            records=[]
            for y in product(*(range(d) for d in sizes[:a])):
                ties+=any(u==v for u,v in zip(x[1:],y))
                total=0
                for b in product(range(2),repeat=a):
                    alt=(x[0],*(y[j] if b[j] else x[1+j] for j in S),*x[a+1:])
                    total+=(-1)**sum(b)*f[alt]
                records.append(total)
            raw=sum(records)/len(records)
            assert raw==proj[x]
            controls+=1
    emit("Categorical parity score including ties",checks=controls,ties=ties)


def complete():
    checks=0
    for m in range(4,17):
        pairs=[{i,i+1} for i in range(m-1)]
        disjoint=[a|b for a,b in combinations(pairs,2) if not a&b]
        for a,b in product(pairs,repeat=2):
            assert any(a|b<=u for u in disjoint)
            checks+=1
    for s in range(1,16):
        for v in range(16):
            correct=(s&v).bit_count()%2
            consistent=[b for b in range(16) if (s&b).bit_count()%2==correct]
            assert len(consistent)==8 and v in consistent
    emit("Padding to two disjoint pairs and completion to four bits",
         layouts=checks,completions=15*16)


if __name__=="__main__":
    variance()
    support()
    parity()
    complete()
