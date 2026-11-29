"""Exact counts and integer ranks for bounded-range lamp walks on a strip."""
from collections import defaultdict
from dataclasses import dataclass
from itertools import product
from math import factorial, prod


@dataclass(frozen=True)
class Arc:
    target: int
    mask: int
    labels: tuple


@dataclass(frozen=True)
class Record:
    counts: tuple
    last: int
    depth: int
    steps: int
    parity: int
    weight: int


EMPTY = Record((), -1, -1, 0, 0, 1)


def multiset_count(counts):
    return factorial(sum(counts))//prod(factorial(n) for n in counts)


def exit_records(arcs,vertex,end,limit,vertices):
    """Each record fixes a local set of exits and its final parent, if needed."""
    for counts in product(range(limit+1),repeat=len(arcs)):
        steps = sum(counts)
        if steps>limit:
            continue
        labels = prod(len(a.labels)**n for a,n in zip(arcs,counts))
        parity=0
        for arc,n in zip(arcs,counts):
            if n%2:
                parity ^= arc.mask
        if not steps or vertex==end:
            yield Record(counts,-1,0 if vertex==end else -1,steps,parity,
                         labels*multiset_count(counts))
            continue
        for i,(arc,n) in enumerate(zip(arcs,counts)):
            if not n or arc.target==vertex:
                continue
            left=list(counts)
            left[i]-=1
            weight=labels*multiset_count(left)
            for depth in range(1,min(limit,vertices-1)+1):
                yield Record(counts,i,depth,steps,parity,weight)


def exit_list(arcs,record,rank):
    counts=list(record.counts)
    if record.last>=0:
        counts[record.last]-=1
    ways=prod(len(a.labels)**n for a,n in zip(arcs,record.counts))
    order,choices=divmod(rank,ways)
    indices=[]
    for _ in range(sum(counts)):
        for i,n in enumerate(counts):
            if n:
                counts[i]-=1
                size=multiset_count(counts)
                if order<size:
                    indices.append(i)
                    break
                order-=size
                counts[i]+=1
        else:
            raise ArithmeticError("missing exit rank")
    if record.last>=0:
        indices.append(record.last)
    result=[]
    for i in indices:
        arc=arcs[i]
        choices,j=divmod(choices,len(arc.labels))
        result.append((arc.target,arc.labels[j]))
    return result


class StripRanks:
    """Count walks from start to end with prescribed XOR of edge masks."""
    def __init__(self,arcs,steps,start=0,end=0,charge=0):
        self.arcs=arcs
        self.steps=steps
        self.start=start
        self.end=end
        n=len(arcs)
        if steps<0 or not (0<=start<n and 0<=end<n) or not 0<=charge<1<<n:
            raise ValueError("invalid strip request")
        width=0
        for p,out in enumerate(arcs):
            seen=set()
            for edge in out:
                if not (0<=edge.target<n and 0<=edge.mask<1<<n) or not edge.labels:
                    raise ValueError("invalid transition")
                if seen.intersection(edge.labels) or len(set(edge.labels))!=len(edge.labels):
                    raise ValueError("a literal label has two transitions at the same head")
                seen.update(edge.labels)
                width=max(width,abs(edge.target-p))
                if edge.mask:
                    low=(edge.mask & -edge.mask).bit_length()-1
                    high=edge.mask.bit_length()-1
                    width=max(width,abs(low-p),abs(high-p))
        self.width=width
        current={((),0):1}
        self.parents=[]
        for p in range(n+width):
            parents=defaultdict(list)
            mass=defaultdict(int)
            records=(exit_records(arcs[p],p,end,steps,n) if p<n else (EMPTY,))
            for rec in records:
                for old,old_mass in current.items():
                    history,used=old
                    total=used+rec.steps
                    if total>steps:
                        continue
                    window=history+(rec,)
                    left=p+1-len(window)
                    center=p-width
                    if center>=0:
                        middle=window[center-left]
                        incoming=0
                        parity=0
                        for j,entry in enumerate(window,left):
                            parity^=(entry.parity>>center)&1
                            if j<n:
                                incoming+=sum(cnt for cnt,edge in zip(entry.counts,arcs[j])
                                              if edge.target==center)
                        if middle.steps-incoming != int(center==start)-int(center==end):
                            continue
                        if parity != (charge>>center)&1:
                            continue
                        if middle.last>=0:
                            parent=arcs[center][middle.last].target
                            if window[parent-left].depth!=middle.depth-1:
                                continue
                    recent=window[-2*width:] if width else ()
                    new=(recent,total)
                    mass[new]+=old_mass*rec.weight
                    parents[new].append((old,rec,old_mass))
            self.parents.append(parents)
            current=mass
        self.ends=[(key,weight) for key,weight in current.items() if key[1]==steps]
        self.count=sum(weight for _,weight in self.ends)

    def unrank(self,rank):
        if not 0<=rank<self.count:
            raise ValueError("rank outside completion fiber")
        for state,size in self.ends:
            if rank<size:
                break
            rank-=size
        exits=[None]*len(self.arcs)
        for p in reversed(range(len(self.parents))):
            for old,rec,previous_mass in self.parents[p][state]:
                size=rec.weight*previous_mass
                if rank<size:
                    local,rank=divmod(rank,previous_mass)
                    if p<len(self.arcs):
                        exits[p]=exit_list(self.arcs[p],rec,local)
                    state=old
                    break
                rank-=size
            else:
                raise ArithmeticError("missing spatial predecessor")
        cursors=[0]*len(exits)
        head=self.start
        word=[]
        for _ in range(self.steps):
            nxt,block=exits[head][cursors[head]]
            cursors[head]+=1
            word.extend(block)
            head=nxt
        if head!=self.end or any(c!=len(row) for c,row in zip(cursors,exits)):
            raise ArithmeticError("last-exit reconstruction failed")
        return tuple(word)
