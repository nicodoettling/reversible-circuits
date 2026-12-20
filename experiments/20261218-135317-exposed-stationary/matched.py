from boolean import T,lift,apply
from pathlib import Path
import math,json
x,info=lift(3,[('and',0,1),('and',3,2)])
y,_=lift(3,[('and',1,2),('and',0,3)])
p=info['start']
g,h=x[p],y[p]
z=T(0,1,2)
assert (g,h)==(T(0,1,3),T(1,2,3))
assert all(apply([z,h,z,z,h,z,h,g],i)==apply([g,h],i) for i in range(16))
orders=[]
for j in range(len(x)+1):
    w=x[:j][::-1]+y[:j]
    f=[apply(w,i) for i in range(1<<info['width'])]
    order=1
    visited=set()
    for i in range(len(f)):
        if i in visited: continue
        r=0
        while i not in visited:
            visited.add(i)
            r+=1
            i=f[i]
        order=math.lcm(order,r)
    orders.append(order)
assert max(orders)==4 and orders[-1]==1 and orders[p:p+2]==[1,2]
print(json.dumps(dict(case='orders',orders=orders,assignments=len(f))))
rows=[json.loads(line) for line in Path('matched.jsonl').read_text().splitlines()]
for k in (0,1):
    group=[r for r in rows if r['mode']==k]
    assert [r['seed'] for r in group]==list(range(54101+10000*k,54105+10000*k))
    a,b,c,d=[sum(r['paired'][i] for r in group) for i in range(4)]
    N=a+b+c+d
    assert N==512
    radius=math.sqrt(2*math.log(80)/N)
    gap=(b-c)/N
    print(json.dumps(dict(case='matched',mode=k,N=N,cells=[a,b,c,d],hits=[b+d,c+d],
                      gap=gap,confidence=[max(-1,gap-radius),min(1,gap+radius)])))
