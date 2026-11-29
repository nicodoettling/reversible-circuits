"""Physical marked intersection game, inverse multiplicity, and two true rows."""
from collections import Counter,defaultdict,deque
from secrets import randbits
import intertwining_v1 as it
import mixed_switch_v1 as switch
import currents_v1 as lit


def joint_current(samples,equal):
    representatives=[]
    rows=[]
    terminals=[]
    names_by_row=[]
    for word,states in samples:
        names=[]
        for state in states:
            loc=next((i for i,old in enumerate(representatives)
                      if state==old or equal(state,old)),None)
            if loc is None:
                loc=len(representatives)
                representatives.append(state)
            names.append(loc)
        names_by_row.append(names)
        rows.append(Counter(zip(names,word,names[1:])))
        terminals.append(names[-1])
    return tuple(rows),tuple(terminals),names_by_row


def canonical_joint(rows,terminals,mark):
    # Root each row at the same physical identity and order row/literal transitions.
    by_color=[lit.undirected_transitions(row) for row in rows]
    names={0:0}
    queue=deque([0])
    while queue:
        here=queue.popleft()
        for color in by_color:
            for tag,target in sorted(color.get(here,{}).items()):
                if target not in names:
                    names[target]=len(names)
                    queue.append(target)
    graphs=tuple(Counter({(names[u],a,names[v]):n for (u,a,v),n in row.items()})
                 for row in rows)
    return graphs,tuple(names[t] for t in terminals),names[mark]


def intersection(rows,terminals):
    visits=[]
    for row,end in zip(rows,terminals):
        count=Counter({end:1})
        for (u,a,v),n in row.items():
            count[u]+=n
        visits.append(count)
    return sum(n*visits[1][v] for v,n in visits[0].items())


def reciprocal_hit(weight,safety,bits):
    if weight<1:
        raise ValueError("intersection multiplicity must be positive")
    width=(weight-1).bit_length()
    for _ in range(safety):
        rank=bits(width)
        if rank<weight:
            return rank==0
    return False


def decode(s,graph_source,bits=randbits):
    m,lam=36*s,18*s
    tries=(m+1)**2*(2*lam+1)
    safety=3*lam+tries.bit_length()+3
    for _ in range(tries):
        rows,ends,mark=graph_source()
        count=intersection(rows,ends)
        if reciprocal_hit(count,safety,bits):
            if ends==(0,0):
                return lit.euler_word(lit.canonical(0,rows[0]),s,bits)
            break
    return (0,)*m


def real_source(s,perm,planted,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    n=1<<(((36*s+64)//416).bit_length()-1)
    k=n.bit_length()-1
    extra=36*s-4*(104*n-16)
    data=switch.payload(s,perm,planted,bits)
    room=n-1
    vector=list(data[:room])
    vector.extend((bits(1) for _ in range(room-len(vector))))
    shared=1+sum(bit<<(i+1) for i,bit in enumerate(vector))
    pairs=[]
    for _ in range(2):
        a,b=bits(n),bits(n)
        pairs.append(it.profiled_banks(s,k,(a,a^shared,b,b^shared),extra))
    comparator=it.Comparator(s,k)
    rows,ends,names=joint_current(pairs,comparator.equal)
    middle=2*(104*n-16)
    mark=names[0][middle]
    if not (mark==names[1][middle] and mark!=0 and ends==(0,0)):
        raise ArithmeticError("failed planted physical intersection")
    return canonical_joint(rows,ends,mark)


def sample(s,perm,bits=randbits):
    return decode(s,lambda:real_source(s,perm,True,bits),bits)
