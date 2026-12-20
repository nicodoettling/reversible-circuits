"""Optional constant-probe profile queries on ordinary-sized digits.

Compile static comparisons to all interval endpoints. Only one crossed
digit is reclassified. This never calls the word decoder.
"""
from bisect import bisect_left


def classify(keys,x):
    i=bisect_left(keys,x)
    return 2*i+int(i<len(keys) and keys[i]==x)


def representatives(keys):
    # Empty classes never occur. Give their table rows an arbitrary value.
    prev=0
    for v in keys:
        yield prev if prev<v else 0
        yield v
        prev=v+1
    yield prev


def join(keys,width):
    """Compile order class of concatenation from the classes of its two parts."""
    high=sorted({x>>width for x in keys})
    low=sorted({x% (1<<width) for x in keys})
    reps=list(representatives(low))
    return [tuple(classify(keys,(x<<width)+y) for y in reps) for x in representatives(high)]


class Digit:
    def __init__(self,keys,width,chunk):
        self.width=width
        self.chunk=chunk
        self.plan=[]
        for i in range(0,width,chunk):
            n=min(chunk,width-i)
            prefix=sorted({x>>(width-i-n) for x in keys})
            col=sorted({x%(1<<n) for x in prefix})
            lookup=tuple(classify(col,x) for x in range(1<<n))
            self.plan.append((i,lookup,join(prefix,n)))

    def __call__(self,value):
        # A binary scan avoids repeated shifts of a long bit string.
        s=format(value,'0%db'%self.width)
        label=1
        for i,lookup,combine in self.plan:
            label=combine[label][lookup[int(s[i:i+self.chunk],2)]]
        return label


class Observer:
    def __init__(self,cursor,intervals):
        self.cursor=cursor
        rows=list(intervals)
        self.names=[key for key,_,_ in rows]
        keys=[end-1 for _,_,end in rows]
        L=cursor.L
        widths=[cursor.first]+[cursor.width]*(L-1)
        w=sum(widths)
        chunk=max(1,(cursor.h+w).bit_length()-1)
        self.head=Digit([x>>w for x in keys],cursor.h,chunk)
        targets=sorted({x%(1<<w) for x in keys})
        self.top=join(keys,w)
        self.forward=[]
        self.backward=[]
        self.local=[]
        self.cross=[]
        self.flags=[None]*L
        right=w
        for length in widths:
            self.cross.append(join(targets,right))
            remaining=right-length
            self.forward.append(join(sorted({x>>remaining for x in targets}),length))
            self.backward.append(join(sorted({x%(1<<right) for x in targets}),remaining))
            self.local.append(Digit([(x>>remaining)%(1<<length) for x in targets],length,chunk))
            right=remaining
        self.cross.append(join(targets,0))
        i=cursor.position()
        for j in range(i):
            self.update(j,j+1)
        for j in range(L,i,-1):
            self.update(j,j-1)

    def update(self,i,j):
        a=min(i,j)
        value=self.local[a](self.cursor.digits[a])
        if i<j:
            prefix=self.flags[a-1] if a else 1
            self.flags[a]=self.forward[a][prefix][value]
        else:
            suffix=self.flags[a+1] if a+1<self.cursor.L else 1
            self.flags[a]=self.backward[a][value][suffix]

    def step(self,rng):
        i=self.cursor.position()
        ok=self.cursor.step(rng)
        j=self.cursor.position()
        if i!=j:
            self.update(i,j)
        return ok

    def profile(self):
        i=self.cursor.position()
        prefix=self.flags[i-1] if i else 1
        suffix=self.flags[i] if i<self.cursor.L else 1
        tail=self.cross[i][prefix][suffix]
        label=self.top[self.head(self.cursor.head)][tail]
        return self.names[label//2]
