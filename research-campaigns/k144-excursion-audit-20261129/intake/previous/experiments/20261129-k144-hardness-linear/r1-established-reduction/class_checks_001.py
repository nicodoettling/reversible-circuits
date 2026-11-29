"""Independent small free-product references for the class stem grammar."""
from collections import Counter
from itertools import product
import json
import platform
import sys

sys.dont_write_bytecode=True
from conjugacy_001 import ClassDecoder, normal_class
from relative_001 import Relative
from quotient_001 import prior

I=prior.literal.ID


def reference_class(word,marks):
    # Direct free product of elementary abelian factors. Merge same-factor ends.
    stack=[]
    for a in word:
        i,h=marks[a]
        if stack and stack[-1][0]==i:
            _,prev=stack.pop()
            h^=prev
        if h:
            stack.append((i,h))
    while len(stack)>1 and stack[0][0]==stack[-1][0]:
        i,h=stack.pop()
        _,other=stack.pop(0)
        if h^other:
            stack.insert(0,(i,h^other))
    if not stack:
        return ()
    return min(tuple(stack[i:]+stack[:i]) for i in range(len(stack)))


def run(alphabet,marks,cores,cap):
    s=Relative(15,alphabet)
    d=ClassDecoder(s,cap)
    grammars=[d.grammar(s.value(w)) for w in cores]
    goals=[reference_class(w,marks) for w in cores]
    results=Counter()
    totals=[]
    for n in range(cap+1):
        obs=[Counter() for _ in cores]
        for w in product(alphabet,repeat=n):
            cl=reference_class(w,marks)
            if cl in goals:
                ix=goals.index(cl)
                q=s.value(w)
                obs[ix][q]+=1
        rows=[]
        for gr,cnt in zip(grammars,obs):
            total=sum(cnt.values())
            assert gr.count(n)==total
            found=Counter(gr.target(n,k) for k in range(total))
            assert cnt==found
            rows.append(total)
        totals.append(rows)
    return {"alphabet":alphabet,"J_order":len(s.reps),"degree":len(s.tops)-1,
            "cores":cores,"cap":cap,"literal_counts_by_length":totals,
            "class_grammar_levels":[len(g.layers) for g in grammars]}


if __name__=="__main__":
    b,c,v=(I[i,0,1,"B"] for i in range(3))
    a=I[0,1,0,"I"]
    first=run((b,c,v),{b:(0,1),c:(1,1),v:(2,1)},
              ((),(b,c,b,c),(b,v,b,v)),8)
    # a commutes with c in the relative group because c is on another axis.
    # b does not commute with a. Thus the relative group is (C2 x C2)*C2.
    second=run(tuple(sorted((a,b,c))),{a:(0,1),c:(0,2),b:(1,1)},
               ((),(b,c,b,c)),7)
    print(json.dumps({"python":platform.python_version(),"s":15,"fixtures":[first,second]},sort_keys=True))
