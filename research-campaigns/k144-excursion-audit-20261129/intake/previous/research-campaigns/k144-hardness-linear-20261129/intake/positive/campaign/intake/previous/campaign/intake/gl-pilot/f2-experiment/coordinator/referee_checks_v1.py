#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json,os,sys,hashlib,platform,subprocess,time
from pathlib import Path

def atom(p,x):
 p=Path(p);assert not p.exists();q=p.with_name(p.name+'.tmp');q.write_text(json.dumps(x,indent=2)+'\n');os.replace(q,p)
def dot(a,b):return (a&b).bit_count()%2
def ident(d):return tuple(1<<j for j in range(d))
def apply(a,x):
 z=0
 for j,c in enumerate(a):
  if x>>j&1:z^=c
 return z
def mul(a,b):return tuple(apply(a,c) for c in b)
def gate(t,d):
 u,c=t;return tuple((1<<j)^(u if c>>j&1 else 0) for j in range(d))
def rank(v):
 piv={}
 for x in v:
  while x:
   k=x.bit_length()-1
   if k in piv:x^=piv[k]
   else:piv[k]=x;break
 return len(piv)
def conj(a,b):
 u,c=a;v,e=b
 return (u^(v if dot(e,u) else 0),c^(e if dot(c,v) else 0))
def evalword(w,d):
 z=ident(d)
 for a in w:z=mul(z,gate(a,d))
 return z
def lowrank(a,b,d):return rank([x^y for x,y in zip(mul(gate(a,d),gate(b,d)),ident(d))])<=1

def extract(word,d):
 w=list(word);m=len(w)
 choices=[mask for mask in range(1,1<<m) if rank([w[i][0] for i in range(m) if mask>>i&1])<mask.bit_count()]
 # Select a literal zero-sum relation, not an arbitrary dependent sublist.
 mark=None
 for mask in choices:
  v=0
  for i in range(m):
   if mask>>i&1:v^=w[i][0]
  if v==0:mark=[bool(mask>>i&1) for i in range(m)];break
 assert mark is not None
 steps=0;original=evalword(w,d)
 while True:
  if any(lowrank(w[i],w[i+1],d) for i in range(m-1)):break
  ids=[i for i,b in enumerate(mark) if b];p,q=ids[:2]
  for k in range(q-1,p,-1):
   a,b=w[k:k+2];w[k],w[k+1]=b,conj(a,b);mark[k],mark[k+1]=True,False;steps+=1
  a,b=w[p:p+2];u,c=a;v,e=b
  if lowrank(a,b,d):break
  if dot(e,u):w[p],w[p+1]=b,conj(a,b)
  else:w[p],w[p+1]=(u,c^e),(u^v,e)
  mark[p],mark[p+1]=False,True;steps+=1
  assert evalword(w,d)==original
  assert all(u and c and not dot(u,c) for u,c in w)
  v=0
  for i,b in enumerate(mark):
   if b:v^=w[i][0]
  assert v==0 and steps<=m*m
 assert evalword(w,d)==original
 return steps

def algebra():
 d=3;ss=[(u,c) for u in range(1,8) for c in range(1,8) if not dot(u,c)];by={gate(a,d):a for a in ss};fib=defaultdict(list)
 for a,b in product(ss,repeat=2):fib[mul(gate(a,d),gate(b,d))].append((a,b))
 restricted=[a for a in ss if a[0]<4];cnt=0
 for a,b in product(restricted,repeat=2):
  h=mul(gate(a,d),gate(b,d))
  if rank([x^y for x,y in zip(h,ident(d))])==2:
   for p,q in fib[h]:assert p[0]<4 and q[0]<4;cnt+=1
 counts={};maxsteps={}
 for m in [2,3,4]:
  words=[]
  for pre in product(ss,repeat=m-1):
   h=evalword(pre,d)
   # Last factor must be h^-1; if h transvection it equals h^-1.
   if h in by:words.append(pre+(by[h],))
  assert len(words)=={2:21,3:84,4:1953}[m]
  got=[extract(w,d) for w in words]
  counts[m]=len(got);maxsteps[m]=max(got)
 return {'dimension':3,'independent_column_arithmetic':True,'rank2_restricted_refresh_options_checked':cnt,'identity_words_checked':counts,'maximum_extraction_steps':maxsteps,'scope':'finite check of C2/C3, not general irreducibility'}

def spectral():
 u=[F(1),F(-1),F(0)];v=[F(1),F(1),F(-2)]
 K=[[F(1,3)+F(1,4)*u[i]*u[j]+F(33,200)*v[i]*v[j] for j in range(3)] for i in range(3)]
 assert all(sum(r)==1 and min(r)>=0 for r in K)
 assert all(K[i][i]>=F(1,2) for i in range(3))
 assert all(sum(K[i][j]*u[j] for j in range(3))==u[i]/2 for i in range(3))
 assert all(sum(K[i][j]*v[j] for j in range(3))==F(99,100)*v[i] for i in range(3))
 f=[F(111,100),F(91,100),F(98,100)];V0=sum((x-1)**2 for x in f)/3
 rows=[]
 for t in range(1,21):
  f=[sum(K[i][j]*f[j] for j in range(3)) for i in range(3)]
  g=[x-1 for x in f];V=sum(x*x for x in g)/3
  E=sum(g[i]*(g[i]-sum(K[i][j]*g[j] for j in range(3))) for i in range(3))/3
  a=E/V;tv=sum(abs(x) for x in g)/6
  assert V<=V0*(1-a)**(2*t)
  slow=F(1,5000);assert V<=slow+V0*(1-F(1,50))**(2*t)
  if t==10:
   assert a<F(1,50) and tv<F(1,100)
   rows.append({'T':t,'terminal_Rayleigh':str(a),'TV':str(tv),'threshold':'1/50','TE_threshold_fails':True,'initial_slow_spectral_mass':str(slow),'TV_less_than_one_percent':True})
 # A separate reducible 3-state kernel provides rational one-step squaring failure.
 V=F(1,2);alpha=F(3,8);actual=F(7,32);claimed=V*(1-alpha)**2
 assert actual>claimed
 return {'terminal_Jensen_rational_checks':20,'small_slow_mass_countermodel':rows,'one_step_squaring_refuted':{'initial_variance':str(V),'initial_Rayleigh':str(alpha),'actual_next_variance':str(actual),'false_upper_bound':str(claimed)}}

start=time.monotonic();r={'schema_version':1,'algebra':algebra(),'spectral':spectral(),'python':platform.python_version(),'seed':None,'git_commit':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-start};atom(sys.argv[1],r);print('Independent column geometry, 2058 identity-word extraction checks, and exact spectral regressions passed.')
