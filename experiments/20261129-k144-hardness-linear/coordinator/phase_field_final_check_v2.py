"""Finite low-dimension and compensated interior checks of the final wrapper."""
import json
import phase_field_v2 as p
am=p.am
g=am.Geometry(15,(0,),[])
l=p.src.rel.Lift(g,1)
assert p.degree(15,g)==0
assert p.plant(15,g,l,0,(),0,(0,0))==()
assert p.observed(g,l,0,())==(0,())
section=p.src.src.phase_marker(0,0,1)
j=p.orbit.high(tuple(a for a in section if a%4!=2))
marks=p.orbit.Marks(j)
for n in (2,4,8):
    f=p.src.native_field.Field(n)
    pair=(3,1)
    w=p.corrected_word(n,pair,marks,section)
    assert f.word_left(marks.read(w),p.src.IDENTITY)==p.src.native_field.companion(*pair)
print(json.dumps(dict(physical_s=15,fixed_marks=540,empty_core=True,compensated_degrees=[2,4,8])))
