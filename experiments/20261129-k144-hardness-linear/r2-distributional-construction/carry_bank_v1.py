"""Linear literal encoding in the sparse mixed-axis carry subgroup."""
from secrets import randbits
import carry_v1 as carry
import cosets_v2 as c

lit = c.literal
DRIVE = (lit.ID[5,0,2,"B"],lit.ID[5,2,0,"I"])
TOGGLE = lit.shear(5,0,1,("B","A"))
EDGES = (DRIVE,DRIVE+TOGGLE)


def point(s,k,address):
    if not (0 <= k < s and 0 <= address < 1<<k):
        raise ValueError("invalid carry address")
    u = carry.witness(s)
    low = c.apply_point(s,carry.conjugator(k,address),u)[5] % (1<<s)
    target = (*u[:5],(1<<s) | low)
    return c.apply_point(s,(DRIVE*k)[::-1],target)


def bank(k,z):
    n = 1<<k
    if z < 0 or z.bit_length() > n:
        raise ValueError("charge has more bits than available addresses")
    active = carry.base_word()
    inactive = (0,)*len(active)
    def tree(level,address):
        if level==k:
            return active if z>>address & 1 else inactive
        out=[]
        for b,g in enumerate(EDGES):
            child = tree(level+1,address | (b<<level))
            out.extend(g[::-1] + child + g)
        return tuple(out)
    return tree(0,0)


def charge(s,k,word):
    result=0
    for b in range(1<<k):
        p=point(s,k,b)
        result |= int(c.apply_point(s,word,p)!=p) << b
    return result


def schedule(s):
    if type(s) is not int or s<15:
        raise ValueError("s must be at least 15")
    ceiling=(36*s+48)//312
    n=1<<(ceiling.bit_length()-1)
    return n.bit_length()-1,n


def three(s,z,other):
    k,n=schedule(s)
    w=bank(k,z)+bank(k,other)+bank(k,z^other)
    return w+(0,)*(36*s-len(w))


def sample(s,bits=randbits):
    k,n=schedule(s)
    return three(s,bits(n),bits(n))
