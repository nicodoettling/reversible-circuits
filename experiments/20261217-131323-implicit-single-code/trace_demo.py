"""One recorded trajectory. Decoding the frames is offline work."""
from pathlib import Path
from random import Random
import json
from codebook import Grouped
from walk import make_cursor
from observe import Observer
from check_grouped import counts

N,M,seed=100,20,71
S=Grouped(N,M)
start=((0,1),)*M
x=make_cursor(S,S.encode(start))
watch=Observer(x,S.intervals())
rng=Random(seed)
data=[]
for t in range(129):
    w=S.decode(x.read())
    q,v=watch.profile()
    assert counts(w)==(q,v)
    data.append(dict(q=q,v=v,p=x.position(),H=x.head,
                     word=[[i+1,j+1] for i,j in w]))
    watch.step(rng)
source=Path(__file__).with_name('trace_template.html').read_text()
print(source.replace('DATA_HERE',json.dumps(data,separators=(',',':'))),end='')
