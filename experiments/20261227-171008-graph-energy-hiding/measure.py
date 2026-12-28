"""Reconstruct a diffusion-mode ratio using the recorded posterior values only."""
import json,sys
from decimal import Decimal as D, getcontext
from collections import defaultdict
from chamber import emit
getcontext().prec=100

def action(x):
    # Scalar generator U up to the factor N^2. x is only needed after slot 7.
    y=[D(0)]*len(x)
    for i in range(len(x)-1):
        block=x[i:i+4]
        m=sum(block)/len(block)
        for q,a in enumerate(block):y[i+q]+=a-m
    return y

def readrow(row,bits):
    N=row['N'];J=row['J'];n=row['P'];start=7
    assert J>=start+3 and N>=start+7 and bits<=n
    scale=D(1<<bits)
    p=[D(1)]
    for a,b in reversed(row['posterior_pairs']):
        a,b=[D(z>>(n-bits)) for z in [a,b]]
        p.append(p[-1]*a*(scale-b)/(scale-a)/b)
    p.reverse()
    assert len(p)==N-start
    y=action(p)
    z=action(y)
    if not y[-1] or not y[J-start]:return None
    lam=z[-1]/y[-1]
    F=-sum(y[J-start:])/y[J-start]
    return lam,F-J

def interpolate(vals):
    weights=[]
    for i,(x,y) in enumerate(vals):
        weight=D(1)
        for j,(z,_) in enumerate(vals):
            if i==j:continue
            if z==x:return None
            weight*=z/(z-x)
        weights.append(weight)
    return sum(a*y for a,(_,y) in zip(weights,vals)),sum(map(abs,weights))

def process(data,sources):
    eig={}
    for s in sources:
        for v in map(json.loads,open(s)):
            if v["k"]==1:eig[v["case"],v["N"],v["J"]]=v
    groups=defaultdict(list)
    for v in map(json.loads,open(data)):
        groups[(v["case"],v["J"])].append(v)
        x,y=readrow(v,v["P"])
        e=eig.get((v['case'],v['N'],v['J']))
        err=D(4*v["max_column_error_units"])/v["lower_column_units"]+D(1)/D(2**v["P"])
        emit(case=v['case'],test="measurement",N=v["N"],J=v["J"],
             guaranteed_posterior_abs_error=float(err),largest_posterior_bias=float(D(v["max_observed_units"])/D(2**v["P"])),
             measured_lambda=str(x)[:24],measured_F_minus_J=str(y)[:24],
             lambda_error=None if not e else abs(float(x)-e["lambda"]),
             response_error=None if not e else abs(float(y)-e["F_minus_J"]))
    for (case,J),rows in groups.items():
        h,L=rows[0]['cap'],rows[0]['L']
        for bits in (32,48,64,80,96,128,192,272):
            est=[readrow(r,bits) for r in rows]
            vals=[x for x in est if x is not None]
            res=interpolate(vals) if len(vals)>=2 else None
            if res:
                z,W=res
                emit(case=case,test="interpolation",bits=bits,J=J,
                     lengths=[r['N'] for r,q in zip(rows,est) if q is not None],
                     expected=h,without=L,readout=float(L*z),rounded=round(L*z),
                     absolute_error=float(abs(h-L*z)),coefficient_sum=float(W))
            else:emit(case=case,test="interpolation",bits=bits,J=J,usable=len(vals),inconclusive=True)

if __name__=="__main__":
    process(sys.argv[1],sys.argv[2:])
