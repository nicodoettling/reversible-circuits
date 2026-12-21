# Q135 audit: random flat to a common exact word

2026-12-20, role 1, checkout 146675c with the shared draft.
Independent single-reader check, not external certification.
**Keep as a conditional reduction. No blocking error found.**
The missing universal reader is not a premise to assume. No
cryptographic assumption, evaluation or attack is used here.

## Frozen claim and dependencies

[flat-vote.md](../flat-vote.md) SHA-256
bbde7f2a108a0b27192753a39f57ad2e3bbfbb200548eef84c78b2679649201f,
lines 16-60: for N=2^n, every fixed polynomial source bound s,
rightmost-first positive NOT/CNOT/Toffoli on n wires, assume
the **algorithmic input to the reduction** is supplied for all
sources through s+3. Use a constant rational 0<beta<=1/64 and

    r=floor(beta n),  J=2^r,  k=floor(n/2)-2r,  l=k+r,
    d=floor(r/4096),  rho=2^(-d),  L=2^(k-3r).

For uniform affine F on k bits into n and independent uniform
J-bit M, the algorithm supplies an n-wire word (one bit) or
Q130 formula of price <=L, or blank. Expected absolute uniform
sign correlation >=rho with M dot X_u is required on the whole
n-bit address, X_u[j]=f(F(u,j)); blank scores zero. The *joint*
public question and full response law must compare for equivalent
spellings. If supplied, December B follows at eventual common
length 2^floor((1-beta/1024)n) with bounded poly(N,s) compilation,
exactness on every tape and the original wires. This is not a
claim for arbitrary changes to the question distribution.

I checked the new proof directly, taking as inputs:

* [Q32](../fixed-subcubes.md) Sections 2-4 including the cited
  P7 routing and sparse correction. Same Q32 hash as [the prior
  audit](../review-q9-q11/cylinders.md) Section 7. I checked the
  hypotheses used for this application, not a fresh audit of P7.
* [Q134](../component-probes.md), as in [my audit](q134-audit.md),
  for joint action on every local label, including extensions of
  the address to an affine injection. [Q130](../formula-products.md)
  and Q129 Section 4 for the alternative formula format.
* Elementary conditional expectation, finite linear algebra, and
  the usual independent bounded-sign tail bound. The Q109 price
  rule is also checked below for this application.

## Vote and smoothing (62-150)

For fixed x and S, translate x to zero. A uniform ordered basis
of S splits into the t columns and the k columns. The latter span
a uniform k-subspace U and are a uniform frame therein. Given the
basis, the offset of the bijection is uniform in the coset, so
the address of x is uniform and independent of the basis. In the
selected slice its offset is x plus the k-frame applied to those
last k address bits. This proves uniform parameterization of
x+U even though t was selected by x.

Orienting by the global table takes the absolute value **before**
averaging over questions. For fixed F,u and actual i, M+e_i has
the same law as the public mask; XOR with the true reference
leaves exactly the signed correctness for this query. The shift
makes the ignored input uniform even for fixed z0. A blank fair
constant contributes zero. The slot is not an extra input to the
predictor outside the shifted address. No per-row sign guarantee
and no independence between siblings is used.

Average over independent uniform S and x. Equivalently first
choose F uniformly, then u,i uniformly and set x=F(u,i). Given
the indicated r-flat, x is uniform there even conditional on F,u.
This justifies projecting g onto row flats. On centered points
the flat walk has eigenvalue 1/J-(1-1/J)/(N-1); adjoint averaging
has the same squared centered operator norm, at most 1/J.

For the remaining conditional variance at x, compare the two
walks on j-spaces. In either walk each distinct neighbor meeting
in dimension j-1 has one path, and the respective diagonal
probabilities are a,b as given in the draft. Removing the
diagonal and normalizing therefore gives the same operator.
The down-then-up walk on the centered space is positive
semidefinite of norm lambda_(j-1), including zero at j=1.
The first walk is I minus (1-a)/(1-b) times I minus the second
walk (i.e. their gaps scale by that factor). Hence

    1-lambda_j >= product_(t=1)^j (2^(t+1)-2)/(2^(t+1)-1)
                = 2^j/(2^(j+1)-1).

All steps have j<n/2 eventually. Uniform flags give the stated
composition; the **squared** contraction is <=2^(k-l), not the
unsquared norm. Conditional variance now gives (135.3).

## Selection, pins and price (152-263)

The bad mass for one bit is <=4(2/J)/rho^2. The probability a
direction exceeds the budget for the union across bits is at most
8n 2^(-r/2+2d), eventually below 1/4. The n^2 independent
directions miss with probability <=4^(-n^2) per orientation.
For fixed proposed direction, quotient shift, x, bit and z0, the
T trials use independent bijections, masks, response coins and
shifts. Even counting ties as errors, the failure bound on a
nondeficient x is exp(-T rho^2/8)<=exp(-16(n+1)^2).
The union over at most 2 n^3 N 2^(n-l) tests precedes any
selection. All these losses are negligible in N. Scan all z0,
then select; the decoder cannot choose a different z0 in each
summand. Use a deterministic tie convention at rendering and in
the scan. Overrides take effect after majority.

For eta=beta/4, Q32 gives b=floor(beta n/64) and
h=floor((n-b-1)/2). Eventually h-l>=eta n/2. At a transition one
main piece contains all the needed h coordinates, so a left
inverse of the h by l chart block has full row rank on the free
address. At an endpoint all main bits are initially available;
deleting three columns loses at most three ranks. In all cases
the kernel on m' external bits has dimension <=n-b-l+3<=n-l.
Extend the row space to full rank by n-l suffix forms (zero pad).
This needs no consistency of the candidate. Keep this same suffix
for all summands at a candidate. Each inverse trial frame, bit
reordering and translation preserves injectivity before gating by
the **live** i,t. One can now use Q134, including on off-branch
inputs. Retain all Q32 consistency checks. At the end sorts use
the original slot comparisons in retained-first order for all
eight specializations as in P7.

A commutator of two conditional triples meeting in one point
implements AND with a factor <=4 per binary level up to additive
local operations; NOT uses inversion and an unconditional triple.
Affine relabelings of triples cost poly(n). Long XORs use one
common order-two double swap followed by conversion once, not
repeated nested XOR. Majority can group three numbers to two
using bitwise full adders (sum and shifted carry) in <=10 binary
AND/NOT levels per layer, using <=3 log2(T+2)+O(1) layers.
Ripple addition and a constant comparison of the last two
O(log T)-bit numbers fit in the remaining 70 log2(T+2)+O(1)
levels. This fits the draft's factor (T+2)^200 up to poly(n).
Formula cost satisfies (beta/4)(k-3r)<=r/4+O(1).

There are 2^(n-k) slices summed across cosets. Print a reference
once per slice, **not** per slot. The two inner price terms after
including trials and majority are, up to poly(n),

    N 2^(-r+402d),   N 2^(-7r/4+402d+o(n)).

Both fit N 2^(-r/2); the separate equality lists fit the same
budget. At fixed beta the Q32 multiplicity bound K is constant.
The label prices beat (32.4); multiplying by 2^(5b) still saves
at least r/2-5r/64 in the exponent. The other tag term is smaller
eventually. The dominant routing loss N 2^(-b/2) saves
beta n/128-O(1), strictly more than beta n/1024. Verification,
the public maximum with s+6, and the length-two and length-five
identities permit exact padding on success and source fallback.
Use Q32's finite exceptions, in particular the parity convention
on one wire. A reversal and one swap suffice for every requested
bit, so s+3 covers all calls.

## Joint comparison (265-315)

At a predetermined schedule index the uniform quotient shift
makes the coset uniform given S. The restricted k-frame is
uniform inside S; given that frame the slice offset is uniform
on the full domain. Without the shift the first coset at zero
would force the offset into S. Given F the posterior on S is
therefore uniform among extensions. There is one quotient shift
per compatible S and one trial offset per completed basis. The
prescribed mask fixes the reference and sibling masks; all other
calls can be sampled retaining exactly those shared objects.
Indices sharing S refer to the same *draw*, not coincidental
equality of two independent draws. The prior slot test, score
orientation and later selection are all postprocessing, not
conditions in the simulation. The count 2 n^3 T 2^(n-k) J
includes every rejected attempt. Nonuniform advice may include
the original pair at a switch on a transformed pair. Independent
private coins at the other positions suffice.

Work in the ideal law before truncating column draws. At most
poly(N) independent-in-rank steps of conditional success >=1/2
give negligible exhaustion with, for example, n^2 tries per
step, also in the switch simulation. Use a common pre-fallback
dummy and charge actual fallback only at the two endpoints.
Polynomially many switches, also across fresh outputs, preserve
the claimed negligible joint gap. This does not require the
average score of a mixed experiment.

## Reproducibility

Python 3.14.4, standard library, no randomness, from the checkout:

    python3 -B experiments/20261219-xio-direct/check_flat_vote.py
    python3 -B experiments/20261219-xio-direct/discovery-resume/check_flat_audit.py

Author output matches [its record](../flat-vote-results.json)
byte for byte. [Independent script](check_flat_audit.py),
[output](flat-audit-results.json): 922 two-walk and 516 affine
rows in dimensions 2 through 6, 1,344 selected slices in dimension
3, 12,600 pinned or unpinned four-position restrictions, and
504 common-suffix basis changes. The rank can drop by all three;
hardwiring t gives an explicit collision. These are checks of
finite identities, not of asymptotic discovery. The first open
step remains Q135 Section 1 on unrestricted short inputs.
