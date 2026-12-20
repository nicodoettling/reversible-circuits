# Q79. A single program that can be issued from either end

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md), via [Q76](independent-batches.md).
A local program can now depend on **private setup** without a
multi-use comparison, even though its public tables are reused.
There are two independent setups. The program can be made from
the private state at either end and the public record at the
other end. Simulation gets neither private state. No property
of a program under several uses is an input to the reduction.
This is a construction problem, not an assumption.

The difficulty with a single shared secret is that a reduction
given a simulated public record may need that very secret in
order to make the other responses. Instead of trying to install
a hidden exceptional coordinate in a linear code, give a slot
two coordinates. The other slots can all be issued without
either missing secret, provided we can switch which end issues
them. The two-coordinate version needs no noise or field premise.

## 1. One-slot target

Take the ordinary generator R and (75.1) from [Q75](open-cycle.md),
the iid payload s, the bit table Y=H(s), and the M-address sign
test and utility convention of Q76. Draw independently

    (P,x) from Left,     (Q,y) from Right.

The records P,Q are public. The states x,y can contain all
setup coins. They need not be short, recoverable from the
records, or independent of them. All procedures have bounded
poly(N) cost and are totalized on their prescribed lengths.
Use a common fixed layout and independent fresh issuance
randomness. Seek

    L(P,Q,x;s),     Rgt(P,Q,y;s),       Sim(Y) -> (P,Q,C),

where L and Rgt emit the same syntactic kind of program C.
Use the following two comparisons at all enlarged nonuniform
poly(N) sizes:

1. **Change ends.** In an honest draw, including uniform s,
   compare L and Rgt given P,Q,s and **both** setup states,
   including all setup coins. Require negligible gap gamma.
   An identical recipe computable at either end gives gamma=0.
2. **Remove both states.** Compare (P,Q,L(P,Q,x;s)) and
   Sim(H(s)) given s, with negligible gap beta. In this game
   neither setup state is given. Sim may choose both records
   **jointly** based on the input table. Define it on every Y.
   There is no prescribed simulator tape or auxiliary opening.

Only honest L needs average correlation >=delta with
(-1)^H(s)_m for uniform m, delta>=2^(-o(n)). Scores on Rgt
and Sim need no separate assumption. The cost uses Q76's packed
option convention. An option is either global, independent of
the current draw, or a bit table specified by **one** of P,Q.
Allow M^omega 2^o(n) global options total, omega<1, and
M^a 2^o(n) options total for each endpoint, with a<1/4.
This is the sum over positions, not the number of records
selected by one honest transcript. Row constants are global
alternatives. A position can select a branch from either record,
and the program can mix and repeat reads from the two records.
There is no free table depending jointly on P,Q. A jointly
computed field of the program itself must fit the printed
instruction choices. A joint bit such as P_m XOR Q_m can be
implemented with constant whole-product overhead if both lookups
are available. See Section 4 for a wider exponent range.

The purpose of the first comparison is local issuance, not
security when a master is revealed in the second comparison.
For instance a public tape algorithm of Q75 Section 4 would
obey the first rule by using no private states. A one-use
algorithm needing a single secret does **not** automatically
obey it.

## 2. Simulation of a whole square

Choose 2a<lambda<1/2 and r=2^floor(lambda b) as in Q76.
Write slots as a rectangle [A] x [B], A the largest power of
two <=sqrt(r), B=r/A. Sample one fresh Left per first coordinate
and one independent Right per second coordinate. For every cell
(u,v) use its independent uniform payload s_uv and L with x_u
on the records P_u,Q_v. The bank is just the records, in order,
with fixed padding. A single slot has exactly the honest one-slot
law; hence the gain at a random slot has not been diluted.

Fix a target (u*,v*) independently of the payloads. First change
every other slot of row u* to Rgt, one at a time. At each change
the supplied pair of setup states and payload suffice to sample
the **entire** context: take fresh independent other states and
payloads, and propagate the supplied states to all incident
uses, including those already switched. No fresh randomness is
shared between two responses except via their setup states.
The cost is at most (B-1) gamma. The choices of positions are
not conditioned on any publication.

Now remove the two target states. Supply their records and
target program via comparison 2. In the rest of the target row
use y_v, v!=v*. Everywhere else use x_u, u!=u*, **including
in the target column**. Generate the same independent other
states and fresh issuance coins. No call needs x_u* or y_v*.
Nor does the packed layout use either. The outside observer
may see every original payload and the target index, since
the one-slot comparison already includes the target payload
and the rest are independent. This costs beta.

On the simulated side this is a bounded sampler given only
the target table, the other payloads and the slot. There is
**no need to switch back** after simulation: the Q76 simulator
may issue the other programs by different rules. In particular
one never needs comparison 1 at a pair of simulated records or
even at one. Thus

    beta_batch <= beta + (B-1) gamma.                             (79.1)

The slot-to-record incidence pattern and all option selections
are included in the comparison. Integrating a uniform target
does not cost a factor r. Use a fixed syntactic default on
ill-formed simulator output, checking lengths and indices only.
No semantic fallback using an unavailable payload is needed.

## 3. Price

At one program position collect the permitted record options
over all A records at the first side and B at the second, and
keep the global choices once. For the actual slot the selected
record has the appropriate coordinate; this reindexing is
a public computation. The summed batch count is at most

    (A+B) M^a 2^o(n) = M^(lambda/2+a) 2^o(n).

Thus alpha=lambda/2+a<lambda in Q76. Nothing in that proof
conditions on the marginal at another slot; in particular
its separate companion schedule still applies. The physical
saving in Q76 is governed by

    tau = min(1-omega, lambda/2-a, 1-2 lambda).

For example lambda=2/5, a=0, omega=0 gives tau=1/5,
and one may take any 0<chi<1/10 in its physical handoff.
The proofs of whole-product control, verification on all inputs,
pinned placements, original-wire action and common padding
are unchanged. Errors and comparison losses are still multiplied
only by polynomials in N. Use Q76 Section 6 and its explicit
separate outer terms for full words, given the two sources,
including unequal lengths, and polynomially many independent
emissions. No comparison at a smaller observation size
is substituted.

Using instead the exact dimensions of the [crossed-scan
packing](binary-route/open-audit.md), Sections 2-4, permits
2a<lambda<=1 and any xi<min(1-omega,lambda/2-a)/4 at its
scalar interface. As noted in the [price review](review-q9-q11/ends-checkpoint.md),
each global option costs I+M L^2 up to subpower factors,
with L<=J, I>=J^3 and M=J 2^o(n). This is O(I) up to
subpowers; omitting the I term could give too large a saving.
For its number r of slots, if necessary take A=ceil(sqrt(r)),
B=ceil(r/A), use the first r cells, leave the rest empty,
and replace B-1 by an upper bound on the other occupied
cells in the target row. The total endpoint options remain
M^(lambda/2+a+o(1)), with the o(1) including any padding.

## 4. Threshold access and more coordinates

More generally take constants d>=2 and 1<=t<d. Use d
independent setups per slot. For each t-subset of their types
allow an issuer using the private states of that subset and
all public records. Require comparison 1 from one fixed
default subset to each subset under disclosure of all d
states on **one independent draw**, and comparison 2 for
the default subset. Price the record options separately per
endpoint as above; no record table depending on a pair is free.
Write l=d-t+1. Take a field of size q, the least power of
two >=max(d,r^(1/l)), and d distinct evaluation points.
Use any r distinct polynomials of degree <l over that field
as slots. A coordinate names the setup of that type indexed
by its field value. Two slots agree in at most l-1=d-t
coordinates by the root bound. Therefore every other slot
has at least t endpoint states not used by the target.

At a fixed target, switch only other slots whose default
subset meets a target vertex, choosing the first legal
replacement subset. Each vertex occurs in at most q^(l-1)
polynomials, by fixing all coefficients except the constant.
Thus the total price and gap satisfy

    alpha = a + lambda/l,     beta_batch <= beta + t q^(l-1) gamma.

The context and final simulation are exactly as in Section 2.
The choice of replacement can depend on the target slot but
not its contents. A field and all indexes can be generated by
bounded polynomial work in N for constant d, for example by
enumerating irreducible binary polynomials. Using just t=1
also permits the simple Cartesian grid without a field.
For l>1 choose lambda such that alpha<lambda. The crossed-scan
version at xi<min(1-omega,lambda-alpha)/4 permits **any fixed
a<1** by increasing d with t=1
and taking lambda=1. With t=d-1 the two-ended exponent is
retained no matter how many states the emitter needs as long
as it can omit any one. No quantitative statement here assumes
d grows with n.

## 5. An exact one-end example and the extra obligation

Here is a useful exact calculation separating the two comparisons.
For this subsection only change the target to a group-valued
one. Fix any finite cyclic group of prime order p, written
multiplicatively with generator g, and public elements G_m. Let
the payload be an exponent s, and the table supplied in simulation
be **all group elements** Y_m=G_m^s. With one private setup choose
an independent uniform exponent x and publish the record
P_m=G_m^x. Give the instruction c=s-x. Read

    P_m G_m^c = Y_m.

Simulation chooses a fresh uniform c and sets P_m=Y_m G_m^(-c).
The whole joint distribution is identical even at every fixed s:
x -> c is a bijection. No private x is given to that observer.
For odd p, bounded generation by reduction of ceil(log2 p)+2n^2
fair bits costs <=2^(-2n^2) per approximation. The proof does
not assume a reference output is random when s is disclosed.
For example after setup one can compute a fixed public sign
of the read group element without changing the comparison.

There is even an ordinary output comparison on random public
G_m for a hidden uniform s: replace one Y_m at a time by an
independent uniform group element, at cost M times the ordinary
DDH term of [Q62](grid-translation.md) Section 1. Embed the two
given group elements as g^s and G_m, keep the others as known
powers of g, and use g^s to generate the unreplaced outputs.
This separate comparison reveals neither s nor its instruction.
It is not the reason the one-end simulation works.

The local cost for this *example* can be charged without a fast
parallel algorithm for the group. Make the abstract instruction
a list of bits of c and a sequential group computation on unique
encodings. If one also wants short whole-product instructions,
a sufficient extra representation condition is a Boolean
depth o(n) circuit for reading the chosen sign given c, G_m
and P_m. This is a separate condition, not implied by the
polynomial-time group syntax in Q62. Then unfolding and the
five-state rule cost 2^o(n) options for poly(n)-bit groups.

The example uses a whole group table, not a simulator given
its one-bit hash. It does not implement (75.1). Even on the
group task, making one record per endpoint and using just one
of the two corresponding instructions supplies no proof of
comparison 1. A direct extension that would suffice is a
distribution of short instructions computable with either
secret, with the same conditional law given *both* states,
and whose joint record law can be generated with just Y.
This is the extra obligation, not a conclusion about DDH.

## 6. A weaker change-of-end test

In the square proof one need not even compare given both
states if one can handle a **single star**. Draw a central
Left and B independent Right records. Give the observer the
right states, all public records, B independent payloads and
the distinguished column v*. Compare the all-L transcript
with the one retaining L only at v* and using Rgt everywhere
else. Do not give the Left state. If the gap is gamma_star,
then (79.1) holds with gamma_star replacing (B-1) gamma:
all other rows can be generated from fresh Left states and
the supplied Right records. In fact the right states can
also be omitted in this star comparison because those other
rows use L. The second comparison only needs the *one* L
response, not any other issuance at the changed records.
The auxiliary right states for v!=v* used to **simulate**
that comparison are fresh samples generated by the reduction.

**Open.** Construct both single-use comparisons for the actual
payload and a useful public reader, or use the star variant.
The grid resolves how to reuse the records and account for
the surrounding transcript. It does not itself give a
functional hiding or constrained-function primitive.
