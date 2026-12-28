"""Reconcile pruned symbolic and all-order truth-column calculations."""
from sparse import emit
import json
from collections import Counter

def items(path,n):
    out=[]
    orders=[]
    for z in map(json.loads,open(path)):
        if 'counts' in z:
            if z['names']!=n:continue
            z=dict(z['counts'],names=n,m=z['m'],classes=z['product_classes'])
            z.setdefault("split",0)
        if 'names' in z and z['names']!=n:continue
        if 'disconnected' in z:
            if n==7:continue
            z=dict(groups4=[[w] for w in z["disconnected"]],parts5=1)
        if 'key' in z:continue
        if 'm' in z:
            orders.append(z.pop("retained",z["reduced"]))
        if 'collisions' in z and n==9:
            assert z['collisions'].pop('parts4_max',2)==2
        if 'groups4' in z:z['groups4']=sorted(sorted(g) for g in z['groups4'])
        out.append(json.dumps(z,sort_keys=True))
    return Counter(out),orders

for n,left,right in [(7,"seven_check","seven_replay"),(9,"nine_check","extras"),(11,"eleven","eleven_replay")]:
    a,x=items(left+'.jsonl',n)
    b,y=items(right+'.jsonl',n)
    assert a==b,(a-b,b-a)
    assert len(x)==len(y)==2 and all(u<=v for u,v in zip(x,y))
    assert y==[json.loads(z)['reduced'] for z in sorted(a,key=lambda z:json.loads(z).get("m",0))
               if "reduced" in json.loads(z)]
    emit(names=n,pruned=x,all_orders=y,match=True,groups=sum(a.values())-3,files=[left,right])
