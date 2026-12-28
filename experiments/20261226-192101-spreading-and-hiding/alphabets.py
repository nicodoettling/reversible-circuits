"""Fixed optional lists used in the five-name residual path searches."""
import itertools
import pathlib
import sys
all=[(i,j,t) for t in range(6) for i,j in itertools.combinations(range(6),2) if t!=i and t!=j]
small=[g for g in all if max(g)<5 and g[2]<3]
bank=[g for g in all if max(g)<5 and g[2]<4]
def put(name,items):
    path=pathlib.Path(sys.argv[1])/(name+".letters")
    assert len(set(items))<=30
    path.write_text(" ".join("".join(map(str,g)) for g in sorted(set(items)))+"\n")
put("core",small)
put("old",[g for g in all if max(g)<5])
put("three",[g for g in all if g[2]<3])
for fixed in (3,4):
    new=[g for g in all if 5 in g and fixed in g and g[2] not in (3,4)]
    put("side"+str(fixed),small+new)
    put("tiny"+str(fixed),[g for g in small if fixed in g or 2 in g]+new)
    put("cross"+str(fixed),small+new+[g for g in all if g[2]==5 and fixed not in g[:2] and min(g[:2])<=1][:5])
    put("wide"+str(fixed),bank+[g for g in new if min(g)<3])
put("top",small+[g for g in all if g[2]==5])
