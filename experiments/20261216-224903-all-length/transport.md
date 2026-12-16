# Positive transport checkpoint

At a marked vertex distinguish the two marked ports regardless of
direction. This is equivalent to ordering siblings. A hold has one marked
port with a dummy bit. Give a further bit to each marked path joining two
holds. Source and sink N in the upper model are the ends of the unique
distinguished path. Treat that path, or the union of all paths between
holds in the lower model, as the root block. Each marked loop is its own
other block. Preserve this partition of vertices.

Sort an adjacent +a,-b pair of charges, where charge is marked outflow
minus inflow and equals ordinary inflow minus outflow. With no direct
edge, interchange. With one direct edge and two remaining stubs, give
the exterior stubs signed outflows x,y. Assigning x to +a leaves a-x on
the internal edge. A negative value belongs to the swapped case. Over
the two assignments the difference of numbers of digits is 2a-x-y=a+b.
Four port choices give surplus 4(a+b). For one external stub the two
internal weights are a,b. The same surplus applies. For a!=b this
contracts to a vertex of charge a-b with two port orders and 2(a+b)
extra choices. For a=b splice the exterior of weight w with its two
digits into one edge with its digit and one more choice among w units.
The factor is 8a. A direct path between two holds contributes exactly
8a in the lower model. At the cut the total weight per block equals
the preceding sum of charges plus one for the upper root. The extra
lower root unit is precisely the two-hold contribution. This matches
block by block. A double edge is an independent unrooted component with
2 sum_{j=1}^{a-1} j(a-j) choices in both models. End with the empty
diagram. The number of interchanges and contractions is polynomial.

All transports preserve connectivity after identifying the root block.
The upper model has n! 2^(m+g) markings per word. The lower model
has (n-1)! 2^(m+g+c) per decorated sequence before component colors,
since g' = g - h/2 + c and there are h dummy bits and h/2 path bits.
Here g=m/2-n+1, h is the hold count, c the lower component count.
Implement, falsify at boundaries and reconstruct the proof independently.
