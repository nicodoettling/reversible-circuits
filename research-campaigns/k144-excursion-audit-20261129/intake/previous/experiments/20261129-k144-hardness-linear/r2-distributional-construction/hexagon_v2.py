"""One-stack heat coefficients in the six-generator hexagon right-angled Coxeter group."""
from collections import Counter
from functools import lru_cache
from math import comb
from secrets import randbits
import owner_voltage_v1 as owner

ROOTS=((0,1),(0,2),(1,2),(1,0),(2,0),(2,1))
BOTTOM=("bottom",)
DONE=("accepted",)
ZERO=(0,0)


def toggle(p,a):
    """Right multiplication in the link <0,4> = C2*C2, encoded by first letter/length."""
    if a not in (0,4):
        return p
    f,n=p
    if not n:
        return (a,1)
    last=f if n%2 else 4-f
    if last==a:
        return (f,n-1) if n>1 else ZERO
    return (f,n+1)


def inv(p):
    f,n=p
    return (4-f,n) if n and not n%2 else p


def next_letter(p):
    f,n=p
    return f,((4-f,n-1) if n>1 else ZERO)


def edge_jobs(phase,a):
    """Finite commutator-kernel graph of the path graph of four Klein four groups."""
    r=max(0,a-1)
    after=phase^(1<<a)
    return tuple(("edge",i,phase&~(1<<(i+1))) for i in range(r))+tuple(
        ("edge",i,after&~(1<<(i+1))) for i in reversed(range(r)))


def adjacent(a,b):
    return (a-b)%6 in (1,5)


def canonical(word):
    """Dependency-stack normal form; output the least available rightmost letter first."""
    piles=[[] for _ in range(6)]
    for a in word:
        if not 0<=a<6:
            raise ValueError("bad hexagon generator")
        neighbors=[b for b in range(6) if b!=a and not adjacent(a,b)]
        if piles[a] and piles[a][-1]:
            piles[a].pop()
            for b in neighbors:
                if piles[b].pop()!=0:
                    raise ArithmeticError("bad dependence pile")
        else:
            piles[a].append(1)
            for b in neighbors:
                piles[b].append(0)
    result=[]
    while any(piles):
        a=next(i for i,p in enumerate(piles) if p and p[-1])
        piles[a].pop()
        result.append(a)
        for b in range(6):
            if a!=b and not adjacent(a,b):
                piles[b].pop()
    return tuple(reversed(result))


class Machine:
    def __init__(self,slots):
        self.slots=tuple(tuple(x) for x in slots)

    def transitions(self,state,top):
        """Output (operation, new pushed symbol, next control), retaining literal multiplicity."""
        if state==DONE:
            return
        pos,e,p,has,jobs=state
        if not jobs:
            if pos==len(self.slots):
                if not has and not e and top==BOTTOM:
                    yield "pop",None,DONE
                return
            for a in self.slots[pos]:
                if a!=5:
                    yield "stay",None,(pos+1,e^(1<<a),toggle(p,a),has,edge_jobs(e,a))
                elif not has:
                    yield "push",("frame",e,p,has),(pos+1,0,ZERO,True,())
                else:
                    yield "stay",None,(pos+1,e,p,has,(("run",inv(p),False),("test",p)))
            return
        task,*tail=jobs
        rest=tuple(tail)
        mode=task[0]
        if mode=="edge":
            op="pop" if top==task else "push"
            yield op,task,(pos,e,p,has,rest)
        elif mode=="run":
            _,r,update=task
            if not r[1]:
                yield "stay",None,(pos,e,p,has,rest)
            else:
                a,remain=next_letter(r)
                jobs=edge_jobs(e,a)+(("run",remain,update),)+rest
                yield "stay",None,(pos,e^(1<<a),toggle(p,a) if update else p,has,jobs)
        elif mode=="test":
            saved=task[1]
            if not e and top[0]=="frame":
                _,old_e,old_p,old_has=top
                yield "pop",None,(pos,old_e,old_p,old_has,(("run",saved,True),)+rest)
            else:
                yield "stay",None,(pos,e,p,has,(("run",saved,False),("freeze",))+rest)
        elif mode=="freeze":
            yield "push",("frame",e,p,has),(pos,0,ZERO,True,rest)
        else:
            raise ValueError("unknown microinstruction")

    def subproblem(self,key):
        state,top=key
        answer=Counter()
        for action,new_top,after in self.transitions(state,top):
            if action=="pop":
                answer[after]+=1
            elif action=="stay":
                row=yield after,top
                answer.update(row)
            else:
                first=yield after,new_top
                for mid,mass in first.items():
                    second=yield mid,top
                    for end,count in second.items():
                        answer[end]+=mass*count
        return answer

    def count(self):
        """Memoized first-pop dependency evaluation using explicit Python frames."""
        target=((0,0,ZERO,False,()),BOTTOM)
        stack=[(target,self.subproblem(target))]
        memo={}
        pending={target}
        result=None
        while stack:
            key,program=stack[-1]
            try:
                need=program.send(result)
            except StopIteration as end:
                result=end.value
                memo[key]=result
                pending.remove(key)
                stack.pop()
                continue
            if need in memo:
                result=memo[need]
            else:
                if need in pending:
                    raise ArithmeticError("cyclic first-pop dependency")
                pending.add(need)
                stack.append((need,self.subproblem(need)))
                result=None
        return memo[target][DONE]

    def fixed(self):
        """Direct execution on singleton slots, independent of the first-pop table."""
        if any(len(x)!=1 for x in self.slots):
            raise ValueError("fixed requires singleton slots")
        stack=[BOTTOM]
        state=(0,0,ZERO,False,())
        while state!=DONE:
            moves=tuple(self.transitions(state,stack[-1]))
            if not moves:
                return False
            (op,new_top,state),=moves
            if op=="push":
                stack.append(new_top)
            elif op=="pop":
                stack.pop()
        return not stack


@lru_cache(maxsize=None)
def coefficient(alphabet,n,target=()):
    target=canonical(target)
    if n<0:
        return 0
    if len(target)>n or (n-len(target))%2:
        return 0
    return Machine((tuple(alphabet),)*n+tuple((x,) for x in reversed(target))).count()


def tag(a):
    return ROOTS.index(owner.lit.SYMBOLS[a][1:3])


class Quotient(owner.quotient.Quotient):
    def prepend(self,a,q):
        if a%4!=2:
            return super().prepend(a,q)
        old=q[0][1] if q and q[0][0]==1 else self.dzero
        tail=q[1:] if old!=self.dzero else q
        h=a//24
        part=canonical((tag(a),)+old[h])
        val=old[:h]+(part,)+old[h+1:]
        return ((1,val),)+tail if val!=self.dzero else tail


class Fiber(owner.quotient.Fiber):
    @lru_cache(maxsize=None)
    def dcounts(self,target):
        # The parent constructor calls with six integer zeros for the root.
        if target==(0,)*6:
            target=((),)*6
        l=self.limit
        joint=(1,)+(0,)*l
        for h,t in enumerate(target):
            tags=tuple(tag(a) for a in self.space.bs if a//24==h)
            row=tuple(coefficient(tags,i,t) for i in range(l+1))
            joint=tuple(sum(comb(i,j)*joint[i-j]*row[j] for j in range(i+1))
                        for i in range(l+1))
        return joint

    def counts(self,q):
        values=self.green
        for kind,syllable in q:
            values=owner.quotient.convolution(values,self.passage(kind,syllable),self.limit)
        return values


def sample(s,bits=randbits):
    if s<15:
        raise ValueError("s must be at least 15")
    m=36*s
    space=Quotient(s)
    return Fiber(space,m).sample((),m,bits)
