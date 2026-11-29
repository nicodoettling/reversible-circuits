"""Compile width-three CNFs to literal K144 words on the exact 36s schedule.

A formula is a sequence of clauses in signed, one-based DIMACS notation.
Variable j is read from row j-1 of block one in coordinate one after the
labels are densely remapped. Coordinate zero is the three-bit work register.
"""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "coordinator"))
from ring_sweep_v1 import INDEX, sweep


@dataclass(frozen=True, slots=True, eq=False)
class Program:
    length: int
    atoms: tuple = ()
    parts: tuple = ()

    def symbols(self, reverse=False):
        if self.parts:
            pieces = reversed(self.parts) if reverse else self.parts
            for child, backward in pieces:
                yield from child.symbols(reverse ^ backward)
        else:
            yield from reversed(self.atoms) if reverse else self.atoms


def literals(*word):
    return Program(len(word), atoms=tuple(word))


def compose(*programs):
    return Program(sum(p.length for p in programs), parts=tuple((p,False) for p in programs))


def commutator(x,y):
    return Program(2*(x.length+y.length), parts=((x,False),(y,False),(x,True),(y,True)))


def gate(axis,i,j,coefficient):
    return literals(INDEX[axis,i,j,coefficient])


@lru_cache(maxsize=6)
def work_bit(i,j):
    k = 3-i-j
    return commutator(gate(0,i,k,"B"),gate(0,k,j,"A"))


def monomial(i,j,tree):
    if isinstance(tree,str):
        return gate(0,i,j,tree)
    left,right=tree
    k=3-i-j
    return commutator(monomial(i,k,left),monomial(k,j,right))


@lru_cache(maxsize=6)
def input_low_bit(i,j):
    p=("B","A")
    word=monomial(i,j,((p,"G"),p))
    first=commutator(word,gate(1,0,1,"I"))
    return commutator(first,gate(1,1,0,"I"))


def balanced(kind,items,empty):
    if not items:
        return ("constant",empty)
    if len(items)==1:
        return items[0]
    mid=len(items)//2
    return (kind,balanced(kind,items[:mid],empty),balanced(kind,items[mid:],empty))


def formula_program(clauses):
    clauses=tuple(tuple(clause) for clause in clauses)
    if any(len(clause)>3 or any(not isinstance(x,int) or x==0 for x in clause)
           for clause in clauses):
        raise ValueError("expected clauses with at most three nonzero integer literals")
    labels=tuple(sorted({abs(x) for clause in clauses for x in clause}))
    index={label:pos for pos,label in enumerate(labels)}
    blocks=[]
    for clause in clauses:
        leaves=[("literal",index[abs(x)],x<0) for x in clause]
        blocks.append(balanced("or",leaves,False))
    formula=balanced("and",blocks,True)

    @lru_cache(maxsize=None)
    def variable(pos,i,j):
        shift=literals(*sweep(1,0,1,1<<pos))
        return commutator(input_low_bit(i,j),shift)

    def build(node,i,j):
        kind=node[0]
        if kind=="constant":
            return work_bit(i,j) if node[1] else literals()
        if kind=="literal":
            word=variable(node[1],i,j)
            return compose(work_bit(i,j),word) if node[2] else word
        k=3-i-j
        left=build(node[1],i,k)
        right=build(node[2],k,j)
        if kind=="or":
            anti_left=compose(work_bit(i,k),left)
            anti_right=compose(work_bit(k,j),right)
            return compose(work_bit(i,j),commutator(anti_left,anti_right))
        return commutator(left,right)

    return labels,build(formula,0,1)


def required_dimension(labels,program):
    return max(15,len(labels),(program.length+5+35)//36)


def scheduled_symbols(s,labels,program):
    if s<required_dimension(labels,program):
        raise ValueError("fixed dimension cannot fit the variables or literal payload")
    yield from program.symbols()
    length=program.length
    if length%2:
        x=INDEX[0,0,1,"I"]
        y=INDEX[0,1,2,"I"]
        z=INDEX[0,0,2,"I"]
        yield from (x,y,x,y,z)
        length+=5
    for _ in range(36*s-length):
        yield 0


def compile_cnf(clauses,s=None):
    labels,program=formula_program(clauses)
    if s is None:
        s=required_dimension(labels,program)
    return s,labels,tuple(scheduled_symbols(s,labels,program))


def assignment_from_point(s,labels,point):
    word=point[1]>>s
    return {label:(word>>pos)&1 for pos,label in enumerate(labels)}


def cnf_value(clauses,assignment):
    return all(any(bool(assignment[abs(x)]) == (x>0) for x in clause) for clause in clauses)
