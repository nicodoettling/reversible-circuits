"""Finite falsification tests for the four-gate hybrid proof. Standard library only."""
import hashlib
import json
from itertools import product
from pathlib import Path
import platform
import subprocess

from local import (T, Tape, alphabet, bfs, bracket, expansion, hybrid_path, inv,
                   lift, path_word, pentagon_graph, pentagon_path, relay, same)


def emit(case, **data):
    print(json.dumps(dict(case=case, **data),sort_keys=True),flush=True)


def rotate_identity():
    """Direct free reduction of the two expansions of DE using [A,C]=1."""
    def reduce(w):
        last = None
        while last != w:
            last = w
            for z in 'abcdeABCDE':
                w = w.replace(z+z.swapcase(),'')
            for i in 'aA':
                for j in 'cC':
                    w = w.replace(j+i,i+j)
        return w

    D,E = 'ABab','BCbc'
    assert reduce(D+E) == reduce('A'+E+'aC'+D+'c') == reduce('ABCabc')
    assert reduce('eAEaCDcCdc') == 'eAEa'
    # The commutator with E inverse has the reverse orientation.
    assert reduce('EAea') != reduce('AEae')
    emit('rotation',free_normal_form=reduce(D+E), inverse_orientation=True)


def native():
    probes=0
    # Distinct and repeated labels. x or y may equal the control of a relay.
    for a,b in product((0,1), repeat=2):
        left = bracket((T(a,2,3),),(T(b,3,4),))
        right = bracket((T(b,2,5),),(T(a,5,4),))
        assert same(left,right) and same(left,inv(left))
        if a == b:
            assert same(left,(T(a,2,4),))
        probes+=1
    # Transport commutator across a gate with two controls.
    w=bracket((T(0,1,2),),(T(2,3,4),))
    assert same(w,bracket((T(0,3,5),),(T(1,5,4),)))
    assert not same(w,(T(0,3,4),))
    emit('relay_rules', probes=probes, transport=True, missing_control_rejected=True)
    for n in (5,6,7):
        a=alphabet(n)
        graph=pentagon_graph(n)
        assert set(graph)==set(product((0,1),a))
        diam=0
        for start in graph:
            _,depth=bfs(graph,start)
            assert len(depth)==len(graph)
            diam=max(diam,max(depth.values()))
        emit('five_graph',n=n,vertices=len(graph),diameter=diam,
             edges=sum(map(len,graph.values()))//2)
        if n>6:
            continue
        rewrites=0
        for g,h in product(a,repeat=2):
            x=expansion(g,n)+(g,)
            y=(h,)+expansion(h,n)
            path=pentagon_path(graph,x,y)
            for u,v in zip(path,path[1:]):
                assert (u[0]==v[0] and same(u[1:],v[1:])) or (
                        u[-1]==v[-1] and same(u[:-1],v[:-1]))
                rewrites+=1
        emit('five_paths',n=n,ordered_pairs=len(a)**2, transitions=rewrites)
    # Literal width-four traces. Move a square across each context, absorb a
    # relay, carry the new five-word back, then convert two such words to squares.
    n=5
    contractions=moves=0
    for g in alphabet(n):
        for length in (0,1,5,11):
            a=alphabet(n)
            context=a[1:1+length]
            w=expansion(g,n)+context+(a[0],)*2+expansion(a[1],n)+(a[1],)
            t=Tape(n,w)
            t.contract(0,4+length)
            t.erase_two_fives(1+length,a[0])
            assert t.word==(g,)+context+(a[0],)*10
            assert same(w,t.word)
            u=t.word
            for i,old,new in reversed(t.steps):
                # Embed changes of width 2 or 3 in actual width-four edges.
                j=min(i,len(u)-4)
                assert u[i:i+len(old)]==new and i+len(old)<=j+4
                v=u[:i]+old+u[i+len(old):]
                assert same(u[j:j+4],v[j:j+4])
                u=v
            assert u==w
            contractions+=1
            moves+=len(t.steps)
    emit('contract_reverse',n=n,contexts=[0,1,5,11],traces=contractions,
         literal_edges_each_direction=moves)


def state_bits(n):
    rows=1<<n
    mask=(1<<rows)-1
    return [mask//((1<<(1<<i))+1) << (1<<i) for i in range(n)]


def sim(bits,word):
    state=bits[:]
    for a,b,c in reversed(word):
        state[c]^=state[a] & state[b]
    return state


def polynomial_checks():
    # Compare independent symbolic formula to exact bit-sliced truth tables.
    # Bit j encodes the result at integer input j on ALL wires, including dirty ones.
    for length in range(1,8):
        n=length+4
        bits=state_bits(n)
        path=tuple(range(3,n))
        samples=0
        for labels in product(((0,),(1,),(0,1)),repeat=length):
            w=path_word(labels,path)
            expect=bits[:]
            trigger=bits[3]
            for label in labels:
                trigger &= bits[label[0]] if len(label)==1 else bits[0]^bits[1]
            expect[-1]^=trigger
            assert sim(bits,w)==expect
            assert sim(bits,inv(w))==expect
            assert sim(bits,path_word(labels[::-1],path))==expect
            samples+=1
        emit('monomials',length=length,n=n,words=samples,states=1<<n)
    bits=state_bits(13)
    # Two selectors, two inputs and one work wire on the base register.
    # Check every full pin transported through every base Toffoli with nonspecial target.
    cases=0
    for mask in range(8):
        def pin(m):
            labels=((0,),(1,))+tuple((x,) if m>>j&1 else (0,x) for j,x in enumerate((2,3,4)))
            return path_word(labels,(5,6,7,8,9,10))
        for g in alphabet(5):
            if g[2]<2:
                continue
            x=3+(mask<<2)
            a,b,c=g
            new=mask ^ ((1<<(c-2)) if x>>a&1 and x>>b&1 else 0)
            assert sim(bits,(g,)+pin(mask)+(g,))==sim(bits,pin(new))
            cases+=1
    emit('pin_transport',n=13,states=1<<13,cases=cases)



def identity_game():
    """Check all n=3 local fibers, including the hidden-update cut identity."""
    from collections import Counter, defaultdict
    from fractions import Fraction
    a = alphabet(3)
    g = a[0]
    G = (g,)*8
    groups = defaultdict(list)
    for w in product(a, repeat=4):
        groups[tuple(sim(state_bits(3),w))].append(w)
    J = {u+inv(v) for group in groups.values() for u in group for v in group}
    assert J == {w for w in product(a, repeat=8) if same(w,())}
    def canonical(w):
        t = Tape(3,w)
        t.put(0,inv(w[4:]))
        for r in range(4):
            i = 3-r
            assert t.word[i] == t.word[i+1]
            t.put(i,(g,g))
            for j in range(i,i+i):
                t.put(j,(t.word[j+2],g,g))
        assert t.word==G and len(t.steps)<=11
        return len(t.steps)
    lengths = Counter(map(canonical,J))
    groups = defaultdict(list)
    for w in J:
        for i in range(5):
            groups[i,w[:i],w[i+4:]].append(w)
    K = {w:Counter() for w in J}
    for group in groups.values():
        for u,v in product(group,repeat=2):
            K[u][v] += Fraction(1,5*len(group))
    assert set(bfs(K,G)[0])==J
    for u,row in K.items():
        assert sum(row.values())==1
        assert all(p==K[v][u] and p>=Fraction(1,5*len(a)**3) for v,p in row.items())
    # Integer test f/8, with accept weights counting occurrences of a specified gate.
    f = {u:u.count(g) for u in J}
    cuts = 0
    for threshold in set(f.values()):
        L = {u for u in J if f[u]>=threshold}
        total = sum(f[u]-sum(p*f[v] for v,p in K[u].items()) for u in L)
        boundary = [p*(f[u]-f[v]) for u in L for v,p in K[u].items() if v not in L]
        assert total==sum(boundary) and all(0<b<=total for b in boundary)
        cuts += len(boundary)
    emit('uniform_block',n=3,identities=len(J),directed_including_loops=sum(map(len,K.values())),
         thresholds=len(set(f.values())),crossings=cuts,paths_by_length=dict(lengths))
    # Verify a full simulation using only identity-block changes for all
    # legal four-gate replacements on n=3, and a fresh middle wire on n=6.
    def check(u,v,context):
        w = u+context+G
        count = 0
        def put(i,new):
            nonlocal w,count
            assert len(new)==8 and same(w[i:i+8],()) and same(new,())
            w=w[:i]+new+w[i+8:]
            count+=1
        for i in range(3+len(context),3,-1):
            put(i+1,(w[i],)*8)
            put(i,G)
        put(4,inv(u)+v)
        put(0,G)
        for i in range(4+len(context)):
            put(i,(w[i+8],)*8)
            put(i+1,G)
        assert w==v+context+G
        return count
    tested=[check(u,inv(w[4:]),a) for w in J for u in [w[:4]]]
    tested.append(check(relay(0,1,2,3),relay(0,1,4,3),alphabet(6)[:13]))
    emit('buffer_for_four',dimensions=[3,6],traces=len(tested),identity_changes=sum(tested))


def boolean_lifts():
    # x AND y using a direct gate versus a dirty copy. Without the guard
    # the programs disagree. The difference is not confined to spin.
    n=14
    bits=state_bits(n)
    s,t,x,y,w0,w1,i,j,k=range(9)
    scratch=tuple(range(9,14))
    work=(w0,w1)
    A=(T(x,y,w1),)
    B=(T(w0,y,w1),T(s,x,w0))
    def code(a):
        return lift(a,work,w1,s,t,i,j,k,scratch)
    def V(a):
        return inv(a)+(T(w1,j,k),)+a
    def guards(prefix):
        tests=((s,), (t,), (s,w0), (s,w1))
        tests+=tuple((v,) if b else (s,v) for v,b in zip((x,y),prefix))
        return path_word(tests,(i,)+scratch[:len(tests)-1]+(j,))
    def leaf(prefix):
        if prefix!=(1,1):
            return ()
        return path_word(((s,),(t,),(s,w0),(s,w1),(x,),(y,)), (i,)+scratch+(k,))
    assert sim(bits,V(A)) != sim(bits,V(B))
    expected=bits[:]
    expected[k] ^= bits[s]&bits[t]&bits[i]&bits[x]&bits[y]&~(bits[w0]|bits[w1])
    words=list(hybrid_path(A,B,guards,(2,leaf),V))
    assert words[0]==code(A) and words[-1]==code(B)
    for word in words:
        assert sim(bits,word)==expected
    wrong=sim(bits,code(()))
    diff=(wrong[k]^expected[k]).bit_count()
    assert diff==1<<(n-7)
    emit('boolean_hybrid',n=n,states=1<<n,macro_states=len(words),gates=[len(code(A)),len(code(B))],
         max_macro_word=max(map(len,words)),wrong_circuit_changed_inputs=diff,
         unguarded_counterexample=True,scope='all-state macro checks, not a local trace')


if __name__=='__main__':
    assert __debug__
    root=Path(__file__).resolve().parent
    emit('metadata', command='python3 -B experiments/'+root.name+'/check.py',
         dependencies='stdlib', python=platform.python_version(),seed=None,
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in root.glob('*.py')})
    rotate_identity()
    native()
    polynomial_checks()
    boolean_lifts()
    identity_game()
