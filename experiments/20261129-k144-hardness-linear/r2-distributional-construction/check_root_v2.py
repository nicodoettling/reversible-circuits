"""The reordered input regression for induced_domain."""
import json
import cosets_v2 as c

s = 15
a = c.literal.ID[0,0,1,"I"]
b = c.literal.ID[0,1,0,"I"]
j = c.subgroup_words(s,(a,))
centers = tuple(c.point_signature(s,w) for w in ((b,),()))
root, graph = c.induced_domain(s,centers,j,(a,b))
assert root == (1,0)
assert len(graph) == 4
assert c.compose(centers[root[0]],c.point_signature(s,j[root[1]])) == c.point_signature(s,())
print(json.dumps({"s":s,"order":["b","identity"],"root":root,"vertices":len(graph),"actual_identity":True}))
