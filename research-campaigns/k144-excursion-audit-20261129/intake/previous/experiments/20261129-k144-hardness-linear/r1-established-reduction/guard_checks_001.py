"""Faithful K144, dense-CNF and exact tiny residue regressions for R1.C/D."""
from itertools import product
from math import gcd
from pathlib import Path
import json
import platform
import random
import sys

sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
OLD=(ROOT/"research-campaigns/k144-hardness-linear-20261129/intake/positive"
     /"campaign/intake/previous/experiment/r1-model")
sys.path.insert(0,str(OLD))
import k144_v1 as m1
import formula_001 as fc
import residue_001 as qr
import dual_mode_001 as dual


def on_point(s,indices,point):
    return m1.eval_word(s,tuple(m1.SYMBOLS[i] for i in indices),point)


def formula_tests():
    inputs=((),((),),((1,),),((-1,),),((1,),(-1,)),((1,-2),),
            ((1,2),(-1,3)),((1000000,-2,7),))
    results=[]
    for clauses in inputs:
        s,labels,word=fc.compile_cnf(clauses)
        count=0
        sat=0
        for bits in product((0,1),repeat=len(labels)):
            assignment=dict(zip(labels,bits))
            value=fc.cnf_value(clauses,assignment)
            sat+=int(value)
            for source in (0,1):
                read=1+sum(b<<(s+i) for i,b in enumerate(bits))
                work=(1<<(2*s)) | (source<<s)
                point=(work,read,3,5,7,9)
                assert fc.assignment_from_point(s,labels,point)==assignment
                want=(work^(source*value),*point[1:])
                assert on_point(s,word,point)==want
                count+=1
        assert len(word)==36*s and on_point(s,word,(0,1,1,1,1,1))==(0,1,1,1,1,1)
        results.append({"clauses":clauses,"s":s,"length":len(word),"trajectories":count,
                        "satisfying_assignments":sat})
    return results


def selector_tests():
    total=0
    rng=random.Random(722977)
    for s in (15,16,31):
        for r in (0,1,3,14,s-1):
            v=fc.literals(*fc.sweep(1,0,1,1<<r))
            for i,j in product(range(3),repeat=2):
                if i==j:
                    continue
                word=tuple(fc.commutator(fc.input_low_bit(i,j),v).symbols())
                for _ in range(2):
                    point=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
                    bit=((point[1]>>(s+r))&(point[0]>>(j*s))&1)
                    expected=(point[0]^(bit<<(i*s)),*point[1:])
                    assert on_point(s,word,point)==expected
                    total+=1
    return total


def arithmetic_tests():
    results=[]
    for modulus,z in ((3,1),(3,2),(21,4),(21,17)):
        width=modulus.bit_length()
        cnf,wires=qr.square_cnf(width,modulus,z)
        truth=[]
        for u,v in product(range(1<<width),repeat=2):
            assign=qr.filled_assignment(cnf,wires,modulus,z,u,v)
            answer=fc.cnf_value(cnf.clauses,assign)
            assert answer==(u*u==v*modulus+z)
            if answer:
                truth.append((u,v))
        results.append({"modulus":modulus,"z":z,"aux_variables":cnf.variables,
                        "clauses":len(cnf.clauses),"satisfying_u_v":truth})
    return results


def mode_tests():
    result=[]
    for clauses in (((1,),),((),)):
        s=30
        sample=(1<<s,1+(1<<s),1,1,1,1)
        for masked in (False,True):
            for seed in (1137,28641):
                getbits=random.Random(seed).getrandbits
                word=dual.paired_formula(s,clauses,getbits,masked)
                x=word[:18*s]
                y=word[18*s:][::-1]
                left=dual.reduce_word(x)
                right=dual.reduce_word(y)
                width=2*((36*s)//16) if masked else 0
                assert left[:width]==right[:width] and len(left)>=width and len(right)>=width
                assert on_point(s,x,sample)==on_point(s,y,sample)
                assert on_point(s,word,sample)==sample
                if not masked:
                    assert (on_point(s,x,sample)!=sample)==bool(clauses[0])
                result.append({"s":s,"seed":seed,"masked":masked,"formula":clauses,
                               "left_core":len(left),"right_core":len(right),
                               "different_literal_halves":x!=y})
    for s in (15,16):
        word=dual.sample(s,random.Random(44100+s).getrandbits)
        assert len(word)==36*s and on_point(s,word,(1,1,1,1,1,1))==(1,1,1,1,1,1)
    return result


def residue_game():
    counts={}
    for bits in (4,5,6):
        for sign in (False,True):
            found=0
            for seed in (1137,28641,440951):
                pair=qr.game_input(bits,sign,random.Random(seed).getrandbits)
                if pair is None:
                    continue
                n,z=pair
                squares={x*x%n for x in range(1,n) if gcd(x,n)==1}
                assert (z in squares)!=sign
                found+=1
            counts[f"{bits}:{sign}"]=found
    for bits in (3,4,17,53):
        assert qr.prime_bits_for_s(qr.min_s(bits))==bits
        assert dual.bits_for_s(dual.min_s(bits))==bits
    return counts


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"formula":formula_tests(),
                      "selector_trajectories":selector_tests(),"square_formula":arithmetic_tests(),
                      "paired_modes":mode_tests(),"tiny_residue_games":residue_game()},
                     indent=2,sort_keys=True))
