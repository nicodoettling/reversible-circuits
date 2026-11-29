#!/usr/bin/env python3
import json, pathlib, os, sys, datetime, hashlib
from fractions import Fraction
# Pure exact arithmetic; no floating spectral estimates.
d=32;m=128; denominator=(1<<(d-1))-1
lhs=4*(1<<(d-1))*(d*m)**2; rhs=denominator**2
assert m==4*d and m>=2*d+6 and m%2==0 and lhs<rhs
# gamma < 2 sqrt(2^(d-1))/(2^(d-1)-1) < 1/(dm).
cp={'posterior_A_each':Fraction(21,2000),'posterior_C_each':Fraction(1,20),'posterior_D':Fraction(879,1000),'gamma':Fraction(1,10),'joint':Fraction(21,2000),'second_posterior':Fraction(21,221)}
assert 2*cp['posterior_A_each']+2*cp['posterior_C_each']+cp['posterior_D']==1
assert cp['joint']>cp['gamma']**2 and cp['second_posterior']<cp['gamma']
# Exact d=128 polynomial-schedule cut-survival bound: d-1 odd; use a rational upper bound for sqrt by ceiling power of two.
d2=128;m2=4*d2;T=d2*d2*m2*m2
phi_upper=Fraction(1<<((d2-1+1)//2),(1<<(d2-1))-1)
assert T*phi_upper<Fraction(1,1000)
result={'schema_version':1,'python':sys.version,'seed':None,'kind':'exact algebraic inequality checks, not kernel enumeration','d32_m128':{'d':d,'m':m,'admitted':True,'squared_lhs':lhs,'squared_rhs':rhs,'strict_inequality':lhs<rhs,'gap_target':str(Fraction(1,d*m))},'cp1':{k:str(v) for k,v in cp.items()},'d128_m512':{'T':T,'escape_union_upper':str(T*phi_upper),'less_than_one_thousandth':True},'code_sha256':hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()}
p=pathlib.Path(sys.argv[1]);q=p.with_name(p.name+'.tmp');q.write_text(json.dumps(result,indent=2)+'\n');os.replace(q,p)
print('Exact integer gap witness, conditional-cut survival bound, and CP1 checks passed.')
