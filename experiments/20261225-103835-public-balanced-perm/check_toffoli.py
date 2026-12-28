"""Exact finite checks for the correlated Toffoli walk and the action comparison."""
from collections import Counter
from itertools import product, permutations, combinations
from fractions import Fraction as F
import json


def row(test,**fields):
    print(json.dumps(dict(test=test,**fields),sort_keys=True))


def rotate(xs,k):
    return xs[k:]+xs[:k]


def check_visits():
    for w in (5,7,9,10,14,18,26):
        count=0
        for phase in range(4):
            sites=list(range(phase,w,4))
            m=len(sites)
            totals=[Counter() for _ in range(2*w)]
            for a,b,c in product(range(w),range(m),range(m)):
                queue=iter(rotate(sites,b)+rotate(sites,c))
                schedule=[]
                for j in rotate(list(range(w)),a):
                    if j in sites:
                        schedule.extend([next(queue),next(queue)])
                    else:
                        schedule.extend([j,j])
                assert len(schedule)==2*w and set(Counter(schedule).values())=={2}
                for t,j in enumerate(schedule):
                    totals[t][j]+=1
                count+=1
            for stat in totals:
                assert len(stat)==w and set(stat.values())=={m*m}
        row("cyclic_shifts",windows=w,schedules=count,positions=2*w)


def replace(x,j,z):
    return (x & ~(1<<j)) | (z<<j)


def part(x,j):
    return (x>>j)&1


def check_sweep():
    # Keep one bit per product block. Enumerate the initial word, extra
    # marked redraw, class redraw, fresh temporary word and reset bit.
    for width in (2,3):
        q=2**width
        total=0
        for half in combinations(range(q),q//2):
            chi=lambda x: int(x not in half)
            cls=[list(half),[x for x in range(q) if x not in half]]
            for j in range(width):
                selected=[Counter(),Counter()]
                for label in (0,1):
                    one=[Counter() for _ in range(2*width)]
                    for x,redraw,mode,rank in product(range(q),range(2),range(2),range(q)):
                        pre=replace(x,j,redraw) if label else x
                        if mode:
                            final=rank
                            keep=chi(final)!=chi(pre)
                        else:
                            final=cls[chi(pre)][rank//2]
                            keep=rank%2
                        if keep: selected[label][x,final]+=1
                        for tmp in range(q):
                            current=pre
                            for step in range(2*width):
                                pos=step%width
                                source=tmp if step<width else final
                                new=replace(current,pos,part(source,pos))
                                one[step][current,new]+=1
                                current=new
                            assert current==final
                    for step,table in enumerate(one):
                        assert len(table)==2*q and len(set(table.values()))==1
                        assert all((x^y) in (0,1<<(step%width)) for x,y in table)
                assert selected[0]==selected[1]
                assert len(selected[0])==q*q and len(set(selected[0].values()))==1
                total+=1
        row("conditional_bit_sweep",width=width,partitions_and_marks=total,
            selected_uniform=True,correct_step_pairs=True)


def check_full_map():
    # End to end all cases of the public construction on a two-bit phase deck.
    # Eight possible rows of (initial order bits, redraw bit) are replicated
    # with a 3-bit dummy row index. One bad row has two grouped locations.
    # A stored extra dummy bit doubles as the unused odd field W[0].
    q=4
    chi=lambda y: ((y>>1)^y)&1
    cls=[[0,3],[2,1]]
    refs=[0,2]
    def J(x,u):
        return cls[chi(x)][u^(x&1)]
    def preimage_pair(a,p):
        x,r=divmod(p%8,2)
        return (replace(x,0,r),part(x,0)) if a else (x,r)
    def row_changed(a,p):
        y,extra=preimage_pair(a,p)
        bit,addr=divmod(y,2)
        z=J(refs[bit],addr)
        # Reconstruct the row from the modified free bits. Use entire good
        # slices for each operation. In this example exclude the first 8.
        adjusted=2*replace(z,0,extra)+part(z,0) if a else 2*z+extra
        return p//8*8+adjusted,bit
    N=64
    bad=8
    groups=2*bad
    reserved=groups*(q-1)
    assert reserved<=N-bad
    fields=list(product(range(2),range(q),range(q),range(2)))
    # v,W,Z,ordinary class seed.
    def entries(a):
        for g in range(groups):
            for f in fields:
                def case(y,g=g,f=f):
                    if y==0:
                        p,c=divmod(g,2)
                        return (p,c,*f),1
                    return (bad+3*g+y-1,0,*f),f[0]
                yield case
        for p in range(bad+reserved,N):
            for v,z,u in product(range(2),range(q),range(2)):
                yield lambda y,p=p,v=v,z=z,u=u: ((p,0,v,y,z,u),v)
        for p in range(bad,N):
            p2,b=row_changed(a,p)
            for v,d,u in product(range(2),range(q),range(2)):
                yield lambda y,p2=p2,b=b,v=v,d=d,u=u: ((p2,1,v,d,y,u),1^b)
    Es = [list(entries(a)) for a in range(2)]
    nf=N*2*len(fields)
    for arr in Es:
        assert len(arr)*q==nf
        assert len({f(y)[0] for f in arr for y in range(q)})==nf
    yes=no=0
    common=None
    for x0,x1 in product(range(q),repeat=2):
        if chi(x0)==chi(x1): continue
        printed=Counter()
        for a in (0,1):
            for f in Es[a]:
                for u,d,e,e2 in product(range(2),repeat=4):
                    y=J((x0,x1)[e] if d else refs[e],u)
                    tape,bit=f(y)
                    printed[a,tape,e^bit,e2]+=1
        if chi(x0):
            assert len(printed)==nf*8 and set(printed.values())=={1}
            yes+=1
        else:
            assert len(printed)==nf*4 and set(printed.values())=={2}
            signs=Counter()
            for a,tape,e1,e2 in printed:
                p,c,v,d,z,u=tape
                x=p%8//2
                pre,_=preimage_pair(a,p)
                # The exceptional record can even reveal the full tape and label.
                record=("bad",a,tape) if p<bad else (x,z if c else J(pre,u))
                signs[record]+=(-1)**(a+e1*e2)
            assert not any(signs.values())
            if common is not None: assert printed==common
            common=printed
            no+=1
    row("public_toy_graph",rows=N,bad_rows=bad,tapes=nf,inputs=nf*8,
        yes=yes,no=no,records=len(signs),nonzero_signed_records=0)


def check_hybrid():
    trials=0
    for width in (2,3):
        q=2**width
        for half in combinations(range(q),q//2):
            s=[1 if x in half else -1 for x in range(q)]
            for table in range(1<<q):
                f=[1 if (table>>x)&1 else -1 for x in range(q)]
                tot=0
                scaled=[q*i for i in f]
                for j in range(width):
                    tot+=sum(scaled[x]*(s[x]-s[x^(1<<j)]) for x in range(q))
                    scaled=[(scaled[x]+scaled[x^(1<<j)])//2 for x in range(q)]
                assert tot==2*q*sum(f[x]*s[x] for x in range(q))
                trials+=1
    row("coordinate_telescope",tests=trials)
    grids=0
    for a,b,c,d in product(range(5),repeat=4):
        S,D=F(a+d,8),F(b+c,8)
        assert S-(S+D)/2==(S-D)/2
        # The average prediction success for a pair game solver.
        assert (S+1-D)/2==F(1,2)+(S-D)/2
        grids+=1
    row("action_games",test_tables=grids)


if __name__=="__main__":
    check_visits()
    check_sweep()
    check_full_map()
    check_hybrid()
