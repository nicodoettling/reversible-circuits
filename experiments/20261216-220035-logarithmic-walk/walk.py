"""One physical tick on an explicit array of reversible Boolean gates.

A gate toggles one bit when two (possibly negated) controls are true.
The finite truth-table compiler below is ONLY a small-instance oracle.
The walk itself permits any reversible decoder with this interface.
"""


class Circuit:
    def __init__(self,n,m,bits,scratch,program):
        self.n,self.m,self.b = n,m,bits
        self.width = (n-1).bit_length()
        self.valid = bits
        self.length = bits+1+2*m*self.width+scratch
        self.program = program

    def blank(self,rank=0):
        out = bytearray(self.length)
        for i in range(self.b):
            out[i] = (rank>>i)&1
        return out

    def gate(self,row,i):
        dest,x,xb,y,yb = self.program[i]
        row[dest] ^= (row[x]==xb and row[y]==yb)

    def decode(self,rank):
        row = self.blank(rank)
        for i in range(len(self.program)):
            self.gate(row,i)
        return row

    def display(self,row):
        if not row[self.valid]:
            return None
        w = self.width
        def get(j):
            base = self.valid+1+j*w
            return sum(row[base+i]<<i for i in range(w))
        return tuple((get(2*j),get(2*j+1)) for j in range(self.m))


def tiny_circuit(n,m,bits,decode):
    """Compile by matching every valid rank. Exponential setup for tests."""
    if not 1<=bits<=15:
        raise ValueError('test compiler supports 1 to 15 rank bits')
    end = bits+1+2*m*(n-1).bit_length()
    program = []
    for r in range(1<<bits):
        w = decode(r)
        if w is None:
            continue
        chain = []
        last,expected = 0,r&1
        for i in range(1,bits):
            chain.append((end+i-1,last,expected,i,(r>>i)&1))
            last,expected = end+i-1,1
        program.extend(chain)
        program.append((bits,last,expected,last,expected))
        loc = bits+1
        for edge in w:
            for a in edge:
                for i in range((n-1).bit_length()):
                    if a>>i&1:
                        program.append((loc,last,expected,last,expected))
                    loc += 1
        program.extend(reversed(chain))
    return Circuit(n,m,bits,bits-1,program)


class Reversible:
    """Supply an already prepared valid rank at setup."""
    def __init__(self,circuit,r):
        self.c = circuit
        self.active = circuit.decode(r)
        assert self.active[circuit.valid]
        self.pending = circuit.blank()
        self.phase = 0
        self.bit_cost = (circuit.b-1).bit_length()

    def move(self,branch,i):
        c = self.c
        if branch==0 and self.phase<len(c.program):
            c.gate(self.pending,self.phase)
            self.phase += 1
        elif branch==1 and self.phase:
            self.phase -= 1
            c.gate(self.pending,self.phase)
        elif branch==2 and self.phase==0 and i<c.b:
            self.pending[i] ^= 1
        elif branch==3 and self.phase==len(c.program) and self.pending[c.valid]:
            self.active,self.pending = self.pending,self.active

    def step(self,rng):
        self.move(rng.getrandbits(3),rng.getrandbits(self.bit_cost))


class Directed:
    """A run of heads launches one independent candidate, then a cleanup."""
    def __init__(self,circuit,r):
        self.c = circuit
        self.active = circuit.decode(r)
        assert self.active[circuit.valid]
        self.pending = circuit.blank()
        self.duration = circuit.b+len(circuit.program)+1+circuit.length
        self.k = (16*self.duration-1).bit_length()
        self.phase = 0

    def move(self,coin):
        c = self.c
        if self.phase<self.k:
            self.phase = self.phase+1 if coin else 0
            return
        i = self.phase-self.k
        if i<c.b:
            self.pending[i] = coin
        elif i<c.b+len(c.program):
            c.gate(self.pending,i-c.b)
        elif i==c.b+len(c.program):
            if self.pending[c.valid]:
                self.active,self.pending = self.pending,self.active
        else:
            self.pending[i-c.b-len(c.program)-1] = 0
        self.phase += 1
        if self.phase==self.k+self.duration:
            self.phase = 0

    def step(self,rng):
        self.move(rng.getrandbits(1))
