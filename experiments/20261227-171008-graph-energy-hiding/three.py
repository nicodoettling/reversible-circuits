"""An interior readout of the edge count from three one-level work values per length."""
from decimal import Decimal as D,getcontext
import sys,json
from chamber import emit
from readwork import recover, estimate
from measure import interpolate
getcontext().prec=102

def readrow(row,bits,j,J):
    P=row["P"]
    def deficit(pos):
        a=row["one_level_work"][pos-row["first"]]
        return D(1)/4-recover(D(a>>(P-bits))/D(2**bits))
    l,m,r=[deficit(t) for t in (j-1,j,j+1)]
    if not m:return
    s=(l+r)/m
    if not (0<s<2):return
    # m=2*g[j]+(2+s)*g[j+1] and l=(2+3s)*g[j]-2*g[j+1]
    ge=((2+s)*l+2*m)/((2+s)*(2+3*s)+4)
    gr=(m-2*ge)/(2+s)
    gl=s*ge-gr
    return estimate({j-1:-gl,j:D(0),j+1:ge,j+2:ge+gr},j,J)

def series(data):
    case=data[0]['case']
    L=data[0]['L'];h=data[0]['cap']
    for bits in (64,96,112,128,144,160,192,272):
        for rate in ([30,32,36,39,42,45] if bits==272 else [36]):
            for J in ([0,8,26] if bits==272 else [8]):
                vals=[]
                for row in data:
                    a=readrow(row,bits,rate*row['N']//100,J)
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
