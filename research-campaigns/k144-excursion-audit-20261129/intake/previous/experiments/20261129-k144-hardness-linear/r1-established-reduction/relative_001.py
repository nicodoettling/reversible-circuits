"""Rooted path lifts of the actual graph of J cosets and literal PDA fiber counts.

Full finite tables have enormous constants. All subgroup tests use the inherited
bounded-word procedure only. Long phase recovery is called on genuine loops.
"""
from collections import Counter
from functools import lru_cache

from quotient_001 import prior


class Relative:
    def __init__(self,s,alphabet=range(144)):
        self.s=s
        self.alphabet=tuple(sorted(set(alphabet)))
        if s<15 or not self.alphabet or not all(0<=a<144 for a in self.alphabet):
            raise ValueError("invalid M1 subalphabet")
        js=tuple(a for a in self.alphabet if a%4!=2)
        bs=tuple(a for a in self.alphabet if a%4==2)
        self.reps=prior.subgroup_words(s,js)
        states=range(len(self.reps))
        self.states=states
        self.mul=tuple(tuple(self.find(u+v) for v in self.reps) for u in self.reps)
        self.inv=tuple(self.find(w[::-1]) for w in self.reps)
        self.local={a:("J",self.find((a,))) for a in js}
        self.edges=[]
        for b in bs:
            direct=self.find((b,))
            if direct is not None:
                self.local[b]=("J",direct)
                continue
            found=None
            for r,rep in enumerate(self.edges):
                for u in states:
                    for v in states:
                        if prior.short.identity(s,self.reps[u]+(rep,)+self.reps[v]+(b,)):
                            found=("B",u,r,v)
                            break
                    if found:
                        break
                if found:
                    break
            if found is None:
                found=("B",0,len(self.edges),0)
                self.edges.append(b)
            self.local[b]=found
        self.hsubs=[]
        self.split=[]
        self.tops=[None]
        for r,b in enumerate(self.edges):
            theta={h:self.find((b,)+word+(b,)) for h,word in enumerate(self.reps)}
            theta={h:k for h,k in theta.items() if k is not None}
            self.hsubs.append(theta)
            parts={}
            for t in states:
                if t in parts:
                    continue
                self.tops.append((t,r))
                for h,image in theta.items():
                    parts[self.mul[t][h]]=(t,image)
            if len(parts)!=len(self.reps):
                raise AssertionError("incomplete right coset transversal")
            self.split.append(parts)

    @lru_cache(maxsize=None)
    def find(self,word):
        for i,rep in enumerate(self.reps):
            if prior.short.identity(self.s,word+rep[::-1]):
                return i
        return None

    @lru_cache(maxsize=None)
    def step(self,p,top,a):
        role=self.local[a]
        if role[0]=="J":
            return (0,None,self.mul[p][role[1]])
        _,left,r,right=role
        t,theta=self.split[r][self.mul[p][left]]
        if t==0 and top is not None and top[1]==r:
            return (-1,None,self.mul[self.mul[top[0]][theta]][right])
        return (1,(t,r),self.mul[theta][right])

    def append(self,state,a):
        stack,p=state
        op,y,q=self.step(p,stack[-1] if stack else None,a)
        if op>0:
            return stack+(y,),q
        if op<0:
            return stack[:-1],q
        return stack,q

    def value(self,word):
        state=((),0)
        for a in word:
            state=self.append(state,a)
        return state

    def spelling(self,state):
        stack,p=state
        return tuple(a for t,r in stack for a in self.reps[t]+(self.edges[r],))+self.reps[p]

    def panel(self):
        panel=[]
        for word in self.reps[1:]:
            if any(prior.apply_point(self.s,word,pt)!=pt for pt in panel):
                continue
            point=None
            for h in range(6):
                for n in range(3*self.s):
                    probe=tuple((1<<n) if i==h else 1 for i in range(6))
                    if prior.apply_point(self.s,word,probe)!=probe:
                        point=probe
                        break
                if point is not None:
                    break
            if point is None:
                f=prior.short.trajectory(self.s,word)
                values=[]
                for n in range(18*self.s):
                    bit=2+n
                    f.require(-bit)
                    if prior.short.satisfiable(f):
                        values.append(0)
                    else:
                        f.clauses.pop()
                        f.require(bit)
                        values.append(1)
                point=tuple(sum(values[3*self.s*h+j]<<j for j in range(3*self.s)) for h in range(6))
                if prior.apply_point(self.s,word,point)==point:
                    raise AssertionError("failed bounded-word witness extraction")
            panel.append(point)
        return tuple(panel)

    def phase(self,stack,panel):
        word=self.spelling((stack,0))
        observations=tuple(prior.apply_point(self.s,word,x) for x in panel)
        phases=[i for i,rep in enumerate(self.reps)
                if observations==tuple(prior.apply_point(self.s,rep,x) for x in panel)]
        if len(phases)!=1:
            raise ValueError("input outside promised rooted coset loops")
        return phases[0]

    def kernel_state(self,stack,panel):
        return stack,self.inv[self.phase(stack,panel)]


class Decoder:
    def __init__(self,space):
        self.space=space

    @lru_cache(maxsize=None)
    def count(self,n,target):
        if n<0:
            return 0
        s=self.space
        # w=(target) iff w followed by the fixed inverse spelling empties the stack.
        seq=[s.alphabet]*n+[(a,) for a in s.spelling(target)[::-1]]+[()]
        size=len(seq)
        rows={}
        for width in range(1,size+1):
            for i in range(size-width+1):
                j=i+width
                for top in s.tops:
                    for p in s.states:
                        if i==size-1:
                            if width==1 and top is None and p==0:
                                rows[i,j,top,p]={0:1}
                            continue
                        acc=Counter()
                        for a in seq[i]:
                            op,y,q=s.step(p,top,a)
                            if op<0:
                                if width==1:
                                    acc[q]+=1
                            elif op==0:
                                if width>1:
                                    acc.update(rows.get((i+1,j,top,q),{}))
                            else:
                                for k in range(i+2,j):
                                    middle=rows.get((i+1,k,y,q),{})
                                    for u,ways in middle.items():
                                        tail=rows.get((k,j,top,u),{})
                                        for finish,cnt in tail.items():
                                            acc[finish]+=ways*cnt
                        if acc:
                            rows[i,j,top,p]=dict(acc)
        return rows.get((0,size,None,0),{}).get(0,0)

    def unrank(self,n,target,rank):
        s=self.space
        if not 0<=rank<self.count(n,target):
            raise ValueError("empty fiber or rank out of range")
        result=[]
        for left in range(n-1,-1,-1):
            for a in s.alphabet:
                remain=s.value((a,)+s.spelling(target))
                count=self.count(left,remain)
                if rank<count:
                    result.append(a)
                    target=remain
                    break
                rank-=count
            else:
                raise ArithmeticError("incomplete literal interval")
        return tuple(result)

    def geometry_ratio(self,stack,m,panel):
        s=self.space
        state=s.kernel_state(stack,panel)
        d=len(s.alphabet)
        numerator=self.count(m,state)*d**m
        denominator=sum(self.count(j,(stack,p))*d**(2*m-j)
                        for j in range(m,2*m+1,2) for p in s.states)
        return numerator,denominator,state
