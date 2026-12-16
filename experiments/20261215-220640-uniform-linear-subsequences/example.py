"""One fixed host with seven successful index sets and just two spellings."""
from collections import Counter
import json
from pathlib import Path
import random

from positions import Certified, exact
from check import certified_distribution, light_distribution, witnesses, words

a,b=(0,1),(1,2)
host=(a,a,a,a,b,b)
valid=witnesses(3,host,4)
counts=Counter(tuple(host[i] for i in mask) for mask in valid)
assert counts=={(a,a,a,a):1,(a,a,b,b):6}
C=Certified(3,host,4,3)
paths,hits,success=certified_distribution(C)
total,peak,biased=light_distribution(3,host,4,words(3,4))
rng=random.Random(71)
sample=exact(3,host,4,rng)
assert sample in valid
row=dict(n=3,m=4,host=host,valid=sorted(valid),counts=[(k,v) for k,v in sorted(counts.items())],
         block_size=3,orders=paths,success=str(success),each=str(success/hits),
         light_paths=total,max_weight=str(peak),cap_one_biased=biased,seed=71,sample=sample)
print(row)
Path('example.json').write_text(json.dumps(row,indent=2)+'\n')
