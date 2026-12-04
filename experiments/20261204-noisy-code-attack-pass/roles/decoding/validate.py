"""Independent finite checks of decoder predicates against explicit codebooks."""
import json
import random
import time

from decode import bounded_batch, core, emit, error_masks, sha
from stream_exact import input_rows, nearest_rows


def main():
    start=time.perf_counter()
    checked=0
    checks=[]
    rng=random.Random(740091)
    for n in (4,8,12,16):
        gates=core.circuit(n,2711+n)
        book=[core.evaluate(gates,s) for s in range(1<<(n//4))]
        values=list(range(1<<n)) if n<=8 else [rng.getrandbits(n) for _ in range(128)]
        for radius in (0,1,2,3):
            masks=error_masks(n,radius)
            for offset in range(0,len(values),16):
                ys=values[offset:offset+16]
                actual=bounded_batch(gates,ys,n,masks)
                expected=[[s for s,c in enumerate(book) if (c^y).bit_count()<=radius] for y in ys]
                assert [sorted(a) for a in actual]==expected
                checked+=len(ys)
            checks.append(dict(n=n,radius=radius,queries=len(values),patterns=len(masks)))
    nearest_checks=0
    for n in (4,8,12,16):
        gates=core.circuit(n,2903+n)
        rows=core.evaluate_rows(gates,input_rows(n,0,1<<(n//4)),1<<(n//4))
        book=core.unpack(rows,1<<(n//4))
        for _ in range(128):
            y=rng.getrandbits(n)
            distances=[(c^y).bit_count() for c in book]
            best=min(distances)
            expected=(best,distances.index(best),distances.count(best))
            assert nearest_rows(rows,len(book),y)==expected
            nearest_checks+=1
    emit(dict(kind='validation',seed=740091,bounded_queries=checked,nearest_queries=nearest_checks,
              cases=checks,total_s=time.perf_counter()-start,
              source_sha256=sha(__file__),decode_sha256=sha(__file__.replace('validate.py','decode.py')),
              stream_sha256=sha(__file__.replace('validate.py','stream_exact.py')),
              status='all exact comparisons passed'))


if __name__=='__main__':
    main()
