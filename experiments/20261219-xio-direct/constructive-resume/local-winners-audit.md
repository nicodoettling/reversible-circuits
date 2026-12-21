# Peer review of Q144: threshold isolation and transport

21 December 2026, Role 2 on 146675c with shared drafts.
**Keep at the stated sufficiency scope. No blocking finding.**
No claim of a general experiment, a comparison for printers
using the source syntax, or a uniform word law. This is a proof
review, not a new experiment or a security test.

Reviewed SHA-256 snapshots:

    81c1c702b9f4066b0a3257e39c7436a26f869519e2f554cc2afc6ff9b48d5a5c  local-winners.md
    0e5bbec91bec41ac03f1837a55143dece45c1bf9dd814b419c3e02f0b9f3da8a  frequency-transport.md
    204f74d5e70dab6313b597b0e6460167ce335dd96112d8252f12f2b27f057bfa  prefix-laws.md
    ab7d43a38c8a05a403351c12ea272be0aca10377a27e84d3303641957933786b  check_local_winners.py

Inputs used: [Q144](../local-winners.md), [Q142](../frequency-transport.md),
[Q141](../prefix-laws.md) Sections 1-3, [Q134](../component-probes.md)
Section 1 and [Q24](../orbit-copies.md) Sections 1-2. I checked
the latter two interfaces, not the earlier proofs behind them.
The [script](../check_local_winners.py) was read, not rerun.

## 1. Sampling and thresholds

Work with N=2^n, 0<eta<=1/16 fixed rational, d=floor((1/2-eta)n),
W=2^d, m=floor(eta n), D=2^m, L<=N^(eta/4). Use Q142's path
length override even though the earlier Q141 statement only
needs polynomial paths. L is still polynomial in N. Use b=rho/32,
K=ceil(256(n+1)/b^2), H=K W. The inverse-polynomial lower
bound on rho is needed for the polynomial factors.

For a signed draw X in {-1,0,1}, E X=u and E X^2=p. Applying
exp(y)<=1+y+y^2 to aX (not to an unbounded centered variable)
gives E exp(a(X-u))<=exp(a^2 p) for |a|<=1. At p<=4r and
|a|=b/(8rW), the exponent per tail over t_r=K r W^2 is at most

    t_r ( -b^2/(8rW^2) + b^2/(16rW^2) ) = -K b^2/16.

This is <=-16(n+1); the two other exponents from Q142 are
<=-K/16 and <=-K/2. Even N^2(d+1) times the sum of the two tail
bounds for the first and third events and the miss bound for
the second is <1. Q142's count convolution and path prefix
conditioning use only rational probabilities, no exact
exponentials. Their common denominator argument still works
with the larger K. Minimize over positive-probability outgoing
edges; ties, helper choices and factor order must all have fixed
public conventions.

For any pair assigned to r by the unsigned frequency, p<1/W
implies p<=r, including frequency zero in the default bin.
Otherwise p<=2f<=4r. For a true pair p>=h>=1/W and r<=3p/2
(or r=1/W<=p), so the first occurrence is within q_r=K/r.
This includes p=1/W and the last bin f=1. Unique bin and first
index are fixed **before** thresholding. Every represented
edge has its own accurate v; no bound is needed for a missing
wrong edge.

True v is >=(1-b)h>1/(2W) and <=1. For a represented wrong
edge and either incident true score h the strict margin is

    (1-b) - (1+rho/4)(1-rho+b) = 11 rho/16 + 31 rho^2/128 > 0.

Write t=1+rho/4. The maximum row score belongs uniquely to the
true edge, so the one selected level j satisfies theta_j<=v_true
and v_true<theta_(j+1)=t theta_j. This covers v_true exactly
on a threshold, including 1 if present, with the sentinel
strictly above 1. At either endpoint v_wrong<v_true/t<theta_j.
Only because both endpoint tests refer to the **same edge score**
is the column isolation automatic. The count of thresholds is
O((n+1)/rho); the ceilings of their products with the t_r can
be taken by integer arithmetic. The powers' rational bit lengths
are polynomial even though their actual denominators can grow.

## 2. Costs on the original wires

For one fixed prefix c the proposed image tests are on the
affine injection z -> (c,z). Q134 therefore acts on the m
prefix bits at price (L+1)2^o(n), even with all suffixes
live. Equality of two images uses a polynomial number of
these copies. First occurrence, count bin and signed threshold
at (r,i) each need O(t_r) summands up to polynomial factors:
q_r<=H<=t_r. For a non-strict signed count cutoff C, use
positivity of sum-C+1. For the upper bin boundary use the
opposite inequality, with the usual extreme-bin special cases.

In Q141's CRT layer choose the bit bound for the full absolute
sum including any constant. The sum for a candidate and the
sum of all candidates each need O(n+log K) bits. The auxiliary
cycles, disjoint swap for even moduli and fresh triple labels
fit into D for large n. A mod-p test copies each summand only
polynomially many times; lifting to a sign by the balanced
carry circuit above those tests has depth O(log n). Composing
the extra existence layer for (144.2) therefore multiplies
the *sum* of the candidate costs by poly(n). The charge is

    (L+1)2^o(n) sum_r q_r t_r
       = (L+1)2^o(n)(d+1)K^2 W^2.

The upper-level emptiness test can be done by negating
existence. The final flag is not recomputed inside every
candidate. The equality against the guarded word costs just
one more pair of image probes, since its literal length is
poly(n)(L+1). The guards themselves need no more than m+2
controls per trie piece plus a spare. They omit *both ends*
of a transposition if either lies in a forbidden prefix.
All thresholds and prefix cases together cost polynomially
many times D copies of the displayed bound.

## 3. Conjugation and residual

Use distinct helpers a,b0,g,h different from c. The original
tests define F_j even if a trajectory is dropped. After
guarding, every middle point of an emitted factor is outside
all four helpers and is its **original** proposed destination.
For selected z there is at most one factor using (a,z) or
(b0,z), and no other middle entry is P(c,z). Thus on this
point there is either exactly that isolated triple or no
factor, without changing any unspecified factors of V_j.
It follows that V_j(a,z) has exactly the value asserted in
Q144. The conclusion does not need V_j to fix any unselected
(a,z). In particular it need not be an involution.

With rightmost actions first, V_j B_j V_j^(-1) replaces the
first entry of each flagged triple by V_j(a,z), fixes the
names of the other two, and introduces no actions on unflagged
triples. Once across all j there is one resulting triple per
z. Retained destinations are distinct, unretained first entries
are distinct a-labels and the other two entries are in g,h.
Hence U_c sends (h,z) to the claimed first entry. Applying a
flag to the guarded graph instead would not prove this.

A union bound over the <=L+1 states of just the selected
occurrence gives 4(L+1)/(D-1) for the failure probability
under uniform helper choice. Visits to c have probability
zero of being forbidden; repeated visited prefixes only
reduce the bound. A path touching a helper may nevertheless
end correctly and need not be counted if (144.4) holds.
The deterministic minimum has total E<=4(L+1)N/(D-1).
Use all ordered choices, or fix the helper roles in increasing
order on a uniformly chosen four-set: the retention count
depends only on the set.

For a suffix flip the failing pairs are disjoint **before**
transport and number <=E over all prefixes. Replacing one
transposition by another costs <=4 in support distance; even
overlapping erroneous images for different prefixes cause
no extra charge by bi-invariance. Each prefix flip is even
for n-m>=2 and the target is even, so the residual is even.
The sparse repair adds poly(n) E gates. This gives per direction

    (L+1)2^o(n)(D W^2+N/D) <= N^(1-3 eta/4+o(1)).

With k=floor(eta n/2), d0=floor(k/100) the saving suffices for
Q24. The assembly terms have respective exponent savings
eta/200 and 11 eta/100 up to o(1), strictly more than eta/400.
There are enough suffix directions. The computed conjugates
are those required by Q24 on the inverse table, so reverse
the final word. The finite conventions and verified fallback
of Q142 apply. Success is deterministic and depends only on
the table, hence gives the same complete padded word on both
equivalent inputs. Failed synthesis has no comparison guarantee.

## 4. Check scope

In the small script positive weights sum to
(1+2)(15+15*7)=360. Each period is traversed in the same fixed
order. First support-entry indices suffice for ordering here
even though the actual trial list would repeat an entry by its
weight. The weak correct mass is 15/120=1/8, largest weak
alternative 7/120; the strong masses are 2/3 and 1/3.
(9/8)^j/32 gives last eligible levels 11 and 25. The count
of helper choices is (5+3)*8*binom(7,4)=2240, with 5*3+3*4=27
full conjugates. This is not a finite check of the signed
concentration or of the asymptotic literal printer. The
example in the manuscript is also consistent: for W>6 a
strong wrong score exceeds a weak correct score. None of
these comparisons constructs the general law in (144.1).
