"""Numerical measurement only from the optimum of the single-level field."""
import sys,json
from decimal import Decimal as D,getcontext
from chamber import emit
from measure import interpolate
getcontext().prec=102

def recover(w):
    # At the maximizer w=t^2*q*(1-q). Newton iteration on positive t.
    if not w:return D("0.25")
    t=(w*16/3).sqrt()
    for _ in range(6):
        q=1/(1+3*t.exp())
        b=q*(1-q)
        t+=(w-t*t*b)/(t*b*(2-t*(1-2*q)))
    q=1/(1+3*t.exp())
    assert abs(t*t*q*(1-q)-w)<D("1e-88")
    return q-t*q*(1-q)

def invert(row,precision):
    V={}
    S=D(2**precision)
    last=row['last']
    for j in range(1,4):V[last+j]=D(1)
    for j in range(last,row['first']-1,-1):
        p=recover(D(row['one_level_work'][j-row['first']]>>(row['P']-precision))/S)
        V[j]=p/(1-p)*sum(V[j+t] for t in (1,2,3))
    return V

def estimate(V,j,J):
    # Fit the low frequency from three consecutive differences.
    g={u:V[u+1]-V[u] for u in range(j-1,j+2)}
    if not g[j]:return None
    s=(g[j+1]+g[j-1])/g[j]
    lam=4-(s**3+2*s**2)/4
    if not (0<lam<1 and 0<s<2):return None
    r=J+1
    for i in range(j-1,r-3,-1):g[i-1]=s*g[i]-g[i+1]
    if j<r+2:return None
    base=(g[r-1]-g[r])/(2-s)
    flux=-sum(D(4-d)/4*sum(sum(g[b] for b in range(i,i+d)) for i in range(r-d,r)) for d in (1,2,3))
    if not base:return None
    return lam,flux/(lam*base)-J

def series(data):
    case=data[0]['case']
    L=data[0]['L'];h=data[0]['cap']
    for bits in (64,96,112,128,144,160,192,272):
        fitted=[invert(row,bits) for row in data]
        for rate in ([30,32,36,39,42,45] if bits==272 else [36]):
            for J in ([0,8,26] if bits==272 else [8]):
                vals=[]
                for row,v in zip(data,fitted):
                    j=rate*row['N']//100
                    a=estimate(v,j,J)
                    if a is None:break
                    vals.append(a)
                z=None if len(vals)!=len(data) else interpolate(vals)
                out=dict(case=case,bits=bits,centile=rate,J=J,expected=h,without=L)
                if z:
                    p,w=z
                    emit(**out,estimate=float(p*L),error=float(abs(p*L-h)),rounded=round(p*L),
                         coefficient_sum=float(w),all_nodes=True)
                else:emit(**out,all_nodes=False)
if __name__=="__main__":
    for file in sys.argv[1:]:
        series(list(map(json.loads,open(file))))
