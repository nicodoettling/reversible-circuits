"""Weighted literal residual WFA for G barriers and six autonomous free stacks."""
from collections import defaultdict, deque
from math import comb


def axis(a):
    return a // 24


def barrier(a):
    return a % 4 == 3


def append_free(word, a):
    if word and word[-1] == a:
        word.pop()
    else:
        word.append(a)


def split_prefix(word):
    done = []
    tracks = [[] for _ in range(6)]
    for a in word:
        if barrier(a):
            for row in tracks:
                done.extend(row)
                row.clear()
            done.append(a)
        else:
            append_free(tracks[axis(a)], a)
    return tuple(done),tuple(tuple(row) for row in tracks)


def residual(word):
    done,tracks=split_prefix(word)
    return done+sum(tracks,())


def tree_heat(degree, n, depth):
    table=[[1]+[0]*depth]
    for _ in range(n):
        prev=table[-1]+[0]
        row=[degree*prev[1]] if depth else [0]
        for d in range(1,depth+1):
            row.append(prev[d-1]+(degree-1)*prev[d+1] if degree else 0)
        table.append(row)
    return table


class AxisStream:
    """Actual counting weights for all length-n strings over the specified alphabet."""
    def __init__(self, n, prefix=(), cap=None, alphabet=tuple(range(144))):
        alphabet=tuple(alphabet)
        if n<0 or len(prefix)>n or len(set(alphabet))!=len(alphabet):
            raise ValueError("invalid word horizon/alphabet")
        if any(not 0<=a<144 for a in alphabet) or any(a not in alphabet for a in prefix):
            raise ValueError("invalid native literal")
        cap=n if cap is None else cap
        if cap<0:
            raise ValueError("negative residual cap")
        fixed,stacks=split_prefix(prefix)
        horizon=n-len(prefix)
        tracks=[tuple(a for a in alphabet if not barrier(a) and axis(a)==h) for h in range(6)]
        gs=tuple(a for a in alphabet if barrier(a))
        heat={d:tree_heat(d,horizon,2*n+1) for d in {len(row) for row in tracks}}
        # Epsilon denotes an internal choice of length or track boundary.
        # A state distinguishes the optional partial block straddling the prefix.
        def row(key):
            kind=key[0]
            if kind=="fixed":
                i=key[1]
                if i<len(fixed):
                    yield fixed[i],("fixed",i+1),1
                else:
                    yield None,("stage",0,0,0,True),1
            elif kind=="stage":
                _,before,used,h,first=key
                if h==6:
                    if before+used==horizon:
                        yield None,("end",),1
                    else:
                        for g in gs:
                            yield g,("stage",before+used+1,0,0,False),1
                else:
                    a=stacks[h] if first else ()
                    for b in range(horizon-before-used+1):
                        if b and not tracks[h]:
                            continue
                        if not b:
                            yield None,("exact",before,used,h,first,0),1
                        else:
                            yield None,("emit",before,used,h,first,b,0,0,-1),comb(used+b,b)
            elif kind=="exact":
                _,before,used,h,first,i=key
                a=stacks[h] if first else ()
                if i<len(a):
                    yield a[i],("exact",before,used,h,first,i+1),1
                else:
                    yield None,("stage",before,used,h+1,first),1
            elif kind=="emit":
                _,before,used,h,first,b,length,match,last=key
                a=stacks[h] if first else ()
                dist=len(a)+length-2*match
                num=heat[len(tracks[h])][b][dist]
                if num:
                    yield None,("stage",before,used+b,h+1,first),num
                if length<len(a)+b:
                    for z in tracks[h]:
                        if z!=last:
                            new=match+int(match==length<len(a) and a[length]==z)
                            yield z,("emit",before,used,h,first,b,length+1,new,z),1
        start=("fixed",0)
        raw={}
        indegree=defaultdict(int)
        pending=[start]
        seen={start}
        while pending:
            key=pending.pop()
            links=list(row(key))
            raw[key]=links
            for _,q,_ in links:
                indegree[q]+=1
                if q not in seen:
                    seen.add(q)
                    pending.append(q)
        queue=deque(key for key in raw if not indegree[key])
        order=[]
        while queue:
            key=queue.popleft()
            order.append(key)
            for _,q,_ in raw[key]:
                indegree[q]-=1
                if indegree[q]==0:
                    queue.append(q)
        if len(order)!=len(raw):
            raise ArithmeticError("unexpected epsilon cycle")
        index={k:i for i,k in enumerate(order)}
        plain=[{} for _ in order]
        terminal=[0]*len(order)
        for key in reversed(order):
            i=index[key]
            terminal[i]=int(key==("end",))
            for z,q,weight in raw[key]:
                j=index[q]
                if z is None:
                    terminal[i]+=weight*terminal[j]
                    for edge,num in plain[j].items():
                        plain[i][edge]=plain[i].get(edge,0)+weight*num
                elif plain[j] or terminal[j]:
                    edge=(z,j)
                    plain[i][edge]=plain[i].get(edge,0)+weight
        start_id=index[start]
        layers=[{start_id}]
        for _ in range(min(cap,n)):
            layers.append({q for i in layers[-1] for _,q in plain[i]})
        ids={(i,l):j for j,(i,l) in enumerate((i,l) for l,states in enumerate(layers) for i in sorted(states))}
        self.edges=[() for _ in ids]
        self.finals={}
        for (i,l),j in ids.items():
            if l+1<len(layers):
                self.edges[j]=tuple((z,ids[q,l+1],v) for (z,q),v in plain[i].items())
            if terminal[i]:
                self.finals[j]=terminal[i]
        self.start=ids[start_id,0]
        self.cap=min(cap,n)

    def mass(self, output):
        live={self.start:1}
        for a in output:
            nxt=defaultdict(int)
            for i,count in live.items():
                for z,q,w in self.edges[i]:
                    if z==a:
                        nxt[q]+=w*count
            live=nxt
        return sum(num*self.finals.get(i,0) for i,num in live.items())
