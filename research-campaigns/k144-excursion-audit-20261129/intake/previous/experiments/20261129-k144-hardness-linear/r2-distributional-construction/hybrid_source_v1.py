"""Full dense-plus-sparse marked physical source, including one-sided semantic folding."""
from collections import Counter
from secrets import randbits

import correction_v1 as correction
import dense_banks_v1 as dense
import intertwining_v1 as sparse
import marked_transport_v1 as marks
import marked_transport_v2 as inverse

lit=sparse.lit


class Sparse:
    def __init__(self,k,z):
        self.k,self.z=k,z
    def narrow(self,f,s,fields):
        return sparse.compact_target(f,s,self.k,self.z,fields) if self.z else fields


class Comparator:
    def __init__(self,s,k,bits):
        self.s,self.k,self.bits=s,k,bits
        self.dense=dense.Comparator(s)
        self.sparse=sparse.Comparator(s,k)

    def equal(self,a,b):
        P,x,u=a
        Q,y,v=b
        if P==Q:
            return self.sparse.equal((x,u),(y,v))
        if not x and not y:
            return self.dense.equal((P,u),(Q,v))
        common=0
        while common<min(len(P),len(Q)) and P[common]==Q[common]:
            common+=1
        P,Q=P[common:],Q[common:]
        delta=sparse.short.cancel(u+v[::-1])
        def back(point):
            return dense.apply_ops(self.s,P,dense.apply_ops(self.s,Q,point),True)
        for point in self.sparse.probes+self.dense.probes_as_list:
            rhs=sparse.single_point(self.s,self.k,x,back(sparse.single_point(self.s,self.k,y,point)))
            if sparse.c.apply_point(self.s,delta,point)!=rhs:
                return False
        d=1
        for op in P+Q:
            d*=op.degree()
        return correction.certified(self.s,delta,Sparse(self.k,x),back,Sparse(self.k,y),d,2,20,self.bits)


def fold_traces(samples,middles,equal):
    offsets=[]
    words=[]
    all_states=[]
    for w,states in samples:
        if len(states)!=len(w)+1:
            raise ValueError("expected one state per physical cut")
        offsets.append(len(all_states))
        all_states.extend(states)
        words.append(w)
    parent=list(range(len(all_states)))
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    def union(i,j):
        i,j=find(i),find(j)
        if i==j:
            return False
        parent[max(i,j)]=min(i,j)
        return True
    for off,w in zip(offsets,words):
        union(0,off)
        union(0,off+len(w))
    first=offsets[0]+middles[0]
    for off,mid in zip(offsets,middles):
        union(first,off+mid)
    reps=[]
    for i,state in enumerate(all_states):
        for j in reps:
            if state==all_states[j] or equal(state,all_states[j]):
                union(i,j)
                break
        else:
            reps.append(i)
    while True:
        table={}
        changed=False
        for off,w in zip(offsets,words):
            for i,a in enumerate(w):
                for u,v in ((off+i,off+i+1),(off+i+1,off+i)):
                    key=(find(u),a)
                    if key in table:
                        changed=union(table[key],v) or changed
                    else:
                        table[key]=v
        if not changed:
            break
    rows=tuple(Counter((find(off+i),a,find(off+i+1)) for i,a in enumerate(w))
               for off,w in zip(offsets,words))
    return marks.canonical_joint(rows,tuple(find(off+len(w)) for off,w in zip(offsets,words)),find(first))


def trace(s,n,k,P,H,bits):
    table=dense.Bank(0,1,2)
    a,b=bits(n),bits(n)
    ops=tuple(dense.TableOp(table,n,t) for t in (a,a^P,b,b^P))
    raw,states=dense.prefix_descriptors(s,ops)
    cut=2*table.cost(n)
    z,v=bits(1<<k),bits(1<<k)
    chunk,desc=sparse.profiled_banks(s,k,(z,z^H,v,v^H),0)
    ps=states[cut][0]
    result=[(d,0,u) for d,u in states[:cut+1]]
    result+= [(ps,x,u) for x,u in desc[1:]]
    result+= [(d,0,u) for d,u in states[cut+1:]]
    w=raw[:cut]+chunk+raw[cut:]
    extra=36*s-len(w)
    if extra<0 or extra%2:
        raise ValueError("hybrid schedule exceeds length")
    for i in range(extra):
        result.append(((),0,(0,) if i%2==0 else ()))
    return (w+(0,)*extra,result),cut+2*(104*(1<<k)-16)


def source(s,bits=randbits):
    table=dense.Bank(0,1,2)
    n=max(1,s//100)
    k=max(0,(max(1,s//100)).bit_length()-1)
    if 4*(table.cost(n)+104*(1<<k)-16)>36*s:
        w=lit.batched(0,0,1)
        w=w+(0,)*(36*s-len(w))
        # Two copies of a known closed bouquet folded at the physically known root.
        named=lit.fold(0,lit.polygon(w))
        row=lit.canonical(0,named)
        return (row,row),(0,0),0
    P,H=bits(n),bits(1<<k)
    rows=[trace(s,n,k,P,H,bits) for _ in range(2)]
    cmp=Comparator(s,k,bits)
    cmp.dense.probes_as_list=list(cmp.dense.probes)
    return fold_traces([r[0] for r in rows],[r[1] for r in rows],cmp.equal)


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    return inverse.decode(s,lambda:source(s,bits),bits)
