"""Generate six-wire forest and circuit states for the interactive illustration."""
from pathlib import Path
from itertools import product
from board import Board
from circuit import validate
from check_forests import the_profile
import json


def describe(b):
    wire,time=b.orders()
    pairs,roots=b.diagram()
    edges=[]
    for group,slots in pairs:
        edges.append([group[0]+1,group[1]+1,sorted(j+1 for j in slots),True])
    def walk(node):
        for child in node.children:
            edges.append([node.root+1,child.root+1,sorted(j+1 for j,_ in child.holds),False])
            walk(child)
    for node in roots:
        walk(node)
    w=b.word(True)
    validate(b.N,w)
    assert the_profile(b.N,w)==b.profile()
    return dict(order=[x+1 for x in wire],clock=[x+1 for x in time],tree=edges,
                gates=[[a+1,c+1] for a,c in w],profile=b.profile())


def demos():
    b=Board(6,6)
    table={}
    profiles=[(3,6),(1,5),(1,4),(0,4),(0,3),(0,2)]
    for p,k,s,r,f in product(range(6),range(3),range(2),range(2),range(2)):
        b.set_orders(range(6),[0,3,1,4,2,5])
        b.front=b.S.front.first[profiles[p]]
        b.cells['wire',0]=4*s
        b.cells['time',1]=2+r
        b.cells['port',0,0]=f
        b.set_choice(1,'tagged',3,6,((1,2,2),(2,4,2),(3,6,2))[k])
        table[''.join(map(str,(p,k,s,r,f)))]=describe(b)
    return table


if __name__=='__main__':
    data=demos()
    path=Path(__file__).with_name('template.html')
    print(path.read_text().replace('FRAMES',json.dumps(data,separators=(',',':'))),end='')
