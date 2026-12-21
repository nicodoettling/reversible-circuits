# Exact majority with strictly five labels

21 December 2026 on 146675c with the experiment delta.
[Q161](../weak-pool.md) Section 6, [near-linear physical
version](physical-majority.md). **Separate proved fallback.**
When even intermediate instructions must be literal A5 options,
strict majority of L>=1 Boolean votes costs at most

    O( L^(23/5) (log(L+2))^O(1) )                             (1)

times the largest operand cost including constants. It needs no
extra addresses or labels. This also applies separately to the
global and batch option bounds. This exponent is an upper bound,
not asserted optimal.

## 1. Twelve copies for carry

Normalize each initial vote once by a fixed whole-product test,
true output a double transposition and false output identity.
See [two holes Section 7](../constructive-resume/report.md).
Relabeling a word, including by an odd bijection, costs one
copy and permits **any** double transposition as its output.
Concatenation with the same true element implements XOR.

Use the permutations (rightmost acts first)

    t=(1 2 3)=(1 2)(4 5) (2 3)(4 5),    v=(1 2)(3 4),
    w=t v t^(-1)=(2 3)(1 4),             d=w v.

Here v,w,d are the three nonidentity elements of one Klein
four group. Let x,y,z be the three input bits. Write

    a=x XOR y,      b=x XOR z.

The desired carry is x XOR (a AND b), since x changes
precisely when both other votes disagree with x. The word

    t^a v^b t^(-a) v^z w^x                                     (2)

has output d to this carry bit. Indeed v^z w^x=v^b d^x,
so (2) is the commutator of t^a and v^b times d^x. The
commutator is d for a=b=1 and identity otherwise. This
also verifies the cases x=y=z=0,1. No representation of
a 3-cycle by a single involution is being assumed:
t^a costs **four** copies using the displayed decomposition
of t and two XORs. Thus (2) costs 4+2+4+1+1=12. The bit
of weight one is v^x v^y v^z, costing three. Both outputs
are ready for another such operation with **no** conversion.

Apply the two words bitwise to any three binary integers,
retaining one parity integer and one carry integer shifted
up by one. Their sum is the original sum. Keep
ceil(log2(L+1)) positions, with absent bits the identity.
There is never an overflow, since the nonnegative integers
in the entire calculation still sum to the original count.

## 2. Scheduling with different delays

Use a private syntactic clock, not a running machine with
stored intermediate values. The L one-bit integers start
at stamp zero. At time s pack the integers **of stamp s**
in triples in fixed order. Give each parity output stamp
s+102 and each carry output stamp s+230. Permanently
retire the zero, one or two leftovers into a final list.
There are at most L-1 operations since each decreases
the number of integers by one. Implement the DAG by
full expansion into words.

Let C include the largest initial per-bit cost after the
one-time normalizations. By induction the cost of each bit
of an integer stamped s is <=C 2^(s/64). Indeed

    3 <= 2^(102/64),       12 <= 2^(230/64).

There are no per-level tests or added nonidentity constants
in (2). The bound counts copies, not shared wires.

Sum the potential 2^(5s/(64*23)) over all currently present
integers using their own stamps, retired and pending ones
included. Because only equal stamps are combined, no
waiting time is charged and the sum never increases:

    2^(510/1472)+2^(1150/1472)
        <= 2^(7/20)+2^(25/32) < 1.275 + 1.72 < 3.

The strict rational bounds follow by raising to powers
20 and 32. The initial potential is L, so no integer
can have stamp beyond (64*23/5) log2 L, and each bit
has cost <= C L^(23/5). At most two integers per stamp
are retired, hence O(log(L+2)) integers of O(log(L+2))
bits. The schedule depends on L only.

Finish by conventional bounded fan-in carry-save reduction
on this last list and parallel final addition and comparison
to floor(L/2), as in [Section 3](physical-majority.md).
Depth O(log log(L+2)+1) costs only polylog(L+2) copies by
the A5 rules, including conversion of each used input to a
5-cycle by fixed tests once. This gives (1), with a single
specified 5-cycle or identity on all five labels. The case
L=1 can instead return the first normalized vote. No new
vote, independence property, or approximation loss occurs.
