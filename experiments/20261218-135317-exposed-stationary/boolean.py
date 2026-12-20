"""Small AND/NOT circuit lift and a complete exposed gate-list demonstration."""
from pathlib import Path
import hashlib,json,math,subprocess,sys
def T(i,j,h):
    assert len({i,j,h})==3
    return (min(i,j),max(i,j),h)

def bracket(a,b):
    return a+b+a[::-1]+b[::-1]

def controlled(labels,registers):
    assert len(registers)==len(labels)+1
    if len(labels)==1:
        return [T(x,*registers) for x in labels[0]]
    r=len(labels)//2
    return bracket(controlled(labels[:r],registers[:r+1]),
                   controlled(labels[r:],registers[r:]))

def lift(k,gates):
    # Input wires then fresh wires for AND(i,j), NOT(i), or CONST0/1.
    # An equal-size pair uses the same dimensions, selectors and registers.
    assert gates
    work=list(range(k,k+len(gates)))
    s=k+len(gates)
    t,i,j,h=s+1,s+2,s+3,s+4
    rows=[]
    for target,gate in zip(work,gates):
        op,*args=gate
        assert all(0<=x<target for x in args)
        if op=='and':
            x,y=args
            rows.append(T(x,y if x!=y else s,target))
        elif op=='not':
            rows.extend([T(args[0],s,target),T(s,t,target)])
        elif op=='one':
            rows.append(T(s,t,target))
        elif op!='zero':
            raise ValueError(op)
    labels=[(s,),(t,)]+[(s,x) for x in work]
    regs=[i]+list(range(h+1,h+len(labels)))+[j]
    X=controlled(labels,regs)
    V=rows+[T(work[-1],j,h)]+rows[::-1]
    # Execution order is rightmost first. V is a literal palindrome.
    code=bracket(X,V)
    return code,dict(s=s,t=t,i=i,h=h,start=len(X),width=max(regs)+1)

def apply(w,x):
    for a,b,c in reversed(w):
        x^=((x>>a)&(x>>b)&1)<<c
    return x

def verify(raw,w,meta):
    for x in range(1<<meta['width']):
        f=int((x&7)==7 and ((x>>3)&3)==0 and (x>>5)&7==7)
        expected=x^(f<<meta['h'])
        assert apply(raw,x)==expected
    # Bit-sliced exact evaluation on 8192 inputs with high wires zero,
    # then an independent set with high wires dirty.
    n=meta['width']
    count=1<<n
    mask=(1<<count)-1
    for extra in (0,1):
        inputs=[mask//((1<<(1<<i))+1)<<(1<<i) for i in range(n)]+[extra*mask]*(26-n)
        out=inputs[:]
        for a,b,c in reversed(w):
            out[c]^=out[a]&out[b]
        inputs[9]^=inputs[0]&inputs[1]&inputs[2]&~inputs[3]&~inputs[4]&inputs[5]&inputs[6]&inputs[7]
        assert out==inputs

def main(binary):
    for b,gates in enumerate([[('and',0,1),('and',3,2)],[('and',1,2),('and',0,3)]]):
        raw,meta=lift(3,gates)
        p=meta['start']
        assert raw[p]==T(b,1+b,3)
        data=''.join('%s %s %s\n'%t for t in raw)
        output=subprocess.check_output([binary,str(44101+b),'22','0'],input=data,text=True)
        words=[tuple(map(int,l.split())) for l in output.splitlines()]
        assert len(words)==(len(raw)+4)*49
        verify(raw,words,meta)
        file=Path('world%d.txt'%b)
        file.write_text(output)
        print(json.dumps(dict(case='release',world=b,seed=44101+b,input_length=len(raw),
              length=len(words),slot=p+2,width=meta['width'],checked=2<<meta['width'],
              hit=T(0,1,3) in words[(p+2)*49:(p+3)*49],file=str(file),
              sha256=hashlib.sha256(file.read_bytes()).hexdigest())))
    rows=[json.loads(line) for line in Path('boolean.jsonl').read_text().splitlines()]
    arms=[[r for r in rows if r['world']==b] for b in [0,1]]
    assert all([r['seed'] for r in arm]==list(range(34101,34105)) for arm in arms)
    k=[sum(r['hits'] for r in arm) for arm in arms]
    delta=(k[0]-k[1])/512
    radius=math.sqrt(math.log(40)/512)
    print(json.dumps(dict(case='boolean',n=26,L=22,N=512,hits=k,gap=delta,
                          confidence=[max(-1,delta-radius),min(1,delta+radius)])))
if __name__=='__main__':
    main(sys.argv[1])
