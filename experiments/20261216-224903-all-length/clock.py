"""Small-step interpreter for any given reversible Boolean program.

Each gate lists a target after zero, one or two controls. Tape cell 0
holds validity, cells 1 through b hold the candidate, then output and
work bits. This is a local instruction interpreter, not a Python compiler.
"""
from dataclasses import dataclass


def compile_local(b,width,gates):
    assert width>b>=1
    program=['R']*(b-1)+['I']
    head=b

    def go(dest):
        nonlocal head
        program.extend(('R' if dest>head else 'L') for _ in range(abs(head-dest)))
        head=dest

    def swap(i):
        go(i)
        program.append('S')

    for gate in gates:
        assert 1<=len(gate)<=3 and len(set(gate))==len(gate)
        assert all(0<=i<width for i in gate)
        order=list(range(width))
        swaps=[]
        for j,x in enumerate(gate):
            for i in range(order.index(x)-1,j-1,-1):
                order[i],order[i+1]=order[i+1],order[i]
                swap(i)
                swaps.append(i)
        go(0)
        program.append(('N','C','T')[len(gate)-1])
        for i in reversed(swaps):
            swap(i)
    go(1)
    return tuple(program)


@dataclass
class Buffer:
    data: list
    head: int=1

    def apply(self,op,direction):
        a,i=self.data,self.head
        if op=='L':
            self.head-=direction
        elif op=='R':
            self.head+=direction
        elif op=='N':
            a[i]^=1
        elif op=='C':
            a[i+1]^=a[i]
        elif op=='T':
            a[i+2]^=a[i]&a[i+1]
        elif op=='S':
            a[i],a[i+1]=a[i+1],a[i]
        else:
            assert op=='I'


def initial(width,b,x):
    return Buffer([0]+[(x>>j)&1 for j in range(b)]+[0]*(width-b-1))


@dataclass
class Walk:
    program: tuple
    b: int
    tapes: tuple
    sigma: int=0
    phase: int=0

    def step(self,action):
        """One integer from 0 to 15. Return whether the display switched."""
        work=self.tapes[1-self.sigma]
        r=self.phase
        if action<2 and r<len(self.program):
            if r<self.b:
                work.data[work.head]=action&1
            work.apply(self.program[r],1)
            self.phase+=1
        elif 2<=action<4 and r>0:
            work.apply(self.program[r-1],-1)
            self.phase-=1
            if r<=self.b:
                work.data[work.head]=action&1
        elif 4<=action<8 and r==len(self.program) and work.data[work.head-1]:
            self.sigma^=1
            return True
        return False

    def stop_on_uniform_word(self,rng):
        """Exact display at a stopping time. Only one trial per passage."""
        while True:
            while self.phase!=0:
                self.step(rng.getrandbits(4))
            while self.phase<len(self.program):
                self.step(rng.getrandbits(4))
            if self.step(rng.getrandbits(4)):
                return self.display()

    def display(self):
        return self.tapes[self.sigma]
