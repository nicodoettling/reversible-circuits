# Q215. Use the private circuit to issue one random XOR check

21 December, 146675c with direct drafts. [Contract](plan.md),
[scope](table-only-scope.md), [ordinary packed menus](
discovery-resume/menu-reset.md), [Q214](paired-sections.md).
**Conditional compiler transfer, not an issuer or a new assumption.**
The input spelling is available on every issuance. The compiler
never has to rediscover it. All published data must still compare.

The improvement over the independent packed menu calculation is
that we can use **one law of random checks**, without presenting
the changing weights or a special set of hard addresses to the
issuer. The vote will not pay a density factor per packed bit.
There is a price: a small positive power of N evaluations of
the **same** private source inside one check. In particular this
does not improve the rate from ordinary polynomial-source menus
alone.

## 1. One sufficient generation problem

Positive NOT/CNOT/Toffoli, n wires, distinct wires per gate,
unordered controls, rightmost gate first. N=2^n, any fixed
polynomial length bound s(n), supplied word R, table P. Take a
rational 0<alpha<=1/4. Use eventual parameters, log base two:

    e=floor(alpha n/10^7),  rho=2^-e,  p=2^(-8e),  t=e+5,
    K=2^ceil(log(16(e+1)/p)),              E=floor(N^(1-alpha)),
    r=floor(alpha n/8), J=2^r, H=N/J,     q=2^(2e).

Split addresses into high u and low v with H and J choices
respectively. A public seed d consists of K independent uniform
triples (b_i,c_i,M_i): a high shift, a low label, and a binary
t by n matrix. Write + for XOR. On high row u set

    Z_d(u) = sum_i M_i P(u+b_i,c_i).

On the first 2^t labels in each row, let F_d XOR this t-bit
quantity into the label, and fix all other addresses. The
target W_d=P F_d is a permutation; each nonzero translation is
even for t>=2. No input wire is initialized.

**Seek** a bounded poly(N) randomized procedure given R and d
returning one ordinary positive n-wire word A of length <=E or
a blank. Require

    Pr_{d,A}[ A(x)=W_d(x) ] >= rho                            (215.1)

at all but E addresses x. A blank never hits. Compare the joint
law (d,A), for uniform d with fresh coins, between any equivalent
sources of the prescribed size, including unequal lengths. The
comparison is negligible in N at all nonuniform poly(N) sizes
given both sources. No comparison conditioned on a fixed seed,
or promise about correlations of hits at different x, is needed.
All descriptions used internally to produce A may be private.

**Conclusion if supplied:** comparison B at eventual length
2^floor(n-e/1000), including poly(N) fresh calls. This length
is Theta(N^(1-epsilon)) with epsilon=alpha/10^10. In fact it
suffices to have the two following contributions separately:

1. q compared ordinary words of length <=E covering P off
   <=N 2^(-7e) addresses with negligible failure.
2. On the checked slice only, an issuer as above satisfying

       Pr_{d,A,u}[ A(u,0)=P(u,Z_d(u)) ] >= rho/2.              (215.2)

   Here and below a t-bit label is embedded in the r low bits.
   This is a *single* average over uniform seeds and rows. No
   pointwise statement is needed for this part. The uniform
   label baseline is 2^-t=rho/32.

Use fresh independent procedures for the two contributions.
Indeed (215.1) implies (215.2), since E/H=o(1). Outside the
reserved labels W_d=P identically. At each good such x the
probability of no hit in q independent calls is at most
exp(-rho q). Replace blanks in this cover with the identity.
A union bound over N and E+H 2^t <= N 2^(-7e) prove item 1.
The compiler can check the cover from P. It need not check
(215.1) or identify its exceptional set.

## 2. A random check loses its bias after local fair replacements

For the mathematical calculation fix any law D of rivals
(x,y), y!=P(x), D_X(x)<=1/(pN). Independently of d,A and
uniform u, use fresh coins at each i as follows, with
x_i=(u+b_i,c_i). Accept with probability p N D_X(x_i).
Upon acceptance draw y_i conditionally from D at x_i, and
switch P(x_i) to y_i on a fair coin. Otherwise use P(x_i).
Repeated addresses still get independent coins. Always reject
zero-mass addresses.

Replace terms one by one in Z_d, keeping **the very same A**
and testing whether A(u,0) equals P(u,current sum). Initially
the average hit is >=rho/2. At the end it is at most

    2^-t + (1-p/2)^K <= rho/16.                               (215.3)

Proof: condition on everything except the fair switch coins.
The sum is uniform on a translate of the span of the accepted
columns M_i(P(x_i)+y_i). For rank k this gives probability
<=2^-k for any one proposed answer, by injectivity of P.
No independence of A from the matrices is being asserted.
Now average the bound, which no longer uses A. For fixed u
the addresses are independent uniform, so acceptances are
independent with probability p. Given addresses, acceptances
and rivals but **not** A or the matrices, the accepted columns
are independent uniform t-bit strings, since each difference
is nonzero. The quantity 2^-k is the fraction of t-bit row
vectors orthogonal to all the columns. The zero vector always
works; each other vector works with probability (1-p/2)^K.
This proves the bound, including the case of no acceptances.

## 3. Pay for one live term only

Pick i uniformly from 1,...,K, sample b_i,M_i and all the
other seed entries. At i leave the label c_i free. For every
v obtain one fresh A_v from the issuer at c_i=v. For each
row u compute a single t-bit table entry C(u) by summing
terms other than i, using the switches of Section 2 at j<i
and the actual values at j>i. Neither C nor its generation
needs v or the current candidate y. Evaluate the vote

    B(x,z) = [ A_v(u,0) = P(u, C(u)+M_i z) ],
        x=(u+b_i,v).                                          (215.4)

Blank means zero. All generation data other than the A_v use
only common tables, seed entries, D, and fresh public choices.

Let Delta_i be the expected drop at switch i in Section 2.
Before acceptance x_i is uniform. Acceptance has probability
p and gives (x_i,y_i) exactly law D. Conditional on this pair,
u is fixed by b_i and x_i's high part; b_i is still uniform,
c_i equals x_i's low part, and all other entries and switches
have exactly the conditional law in (215.4). Only the marginal
of A_v at this v is needed. The fair coin gives

    Delta_i = (p/2) E_{B|i} E_D[ B(x,P(x))-B(x,y) ].

Thus, with gamma=rho/(8 K p),

    E_B E_D[ B(x,P(x))-B(x,y) ] >= 7 rho/(8 K p) >= 4 gamma.  (215.5)

There is **no factor p^t**. We compensated by K of order
(e+1)/p and only use one live label. The sum of the other
K-1 terms costs exactly t stored bits per high row. The
probability of obtaining gain >=gamma is at least gamma
by boundedness. No oracle queries to P are used at run time;
Section 5 charges for the literal lookup.

## 4. Why joint random-seed comparison suffices

The bundle of J words at a fixed i shares most of its seed;
it is not a collection of independent (d,A) pairs. Switch
the words in increasing order of v. A reduction receives a
uniform-seed challenge (d,A), uses its c_i as the switch index,
and generates every earlier word from one known spelling and
every later word from the other, replacing c_i by the required
label in each call. The other seed entries are independent of
c_i. The compiler does not need to be told which v was switched.
The signed comparison difference of this experiment is exactly
the bundle difference divided by J, by telescoping over uniform
c_i. This works even for a test given the common seed entries
and both spellings. There is no sampling conditioned on a rare
event. A missing comparison of the *joint* seed and word would
not suffice.

Only fresh bundles are used. The history, including D, may be
fixed as polynomial advice or simulated from the known sources.
All other steps of a trial, including choosing a vote by its
actual table score, are common processing. The same hybrid
works for the independent cover calls and all subsequent
polynomially many trials and final fresh calls. A fallback
using the supplied R is treated separately on the honest
endpoints, not claimed to be common processing.

## 5. Selection, printing and exactness

Use the cover as in [the vote and price argument](
discovery-resume/menu-reset.md) Sections 5-6 with these changes.
A risk is a pair (x,j) where the jth cover word is wrong at x.
Use cap 1/L per risk, L=q p N=N 2^(-6e). If there are <=L risks
choose index one. Otherwise start uniformly on risks. The law
of (x,cover_j(x)) always has D_X<=q/L, as required. At each
round generate up to ceil(8(n+1)^2/gamma) independent votes
and keep the first with verified mean gain >=gamma. Exhaustion
is negligible even after a polynomial union bound.

For each risk multiply its current mass by 1-(gamma/4)G where
G is the verified difference in (215.5) on that risk. Normalize
by scaling with clipping at 1/L, capping largest masses first.
For any comparator law V on the risks under the same cap, its
relative entropy to the new weights minus that to the old is
at most

    (gamma/4) E_V G + (gamma/4)^2 - gamma^2/4.

This follows from -ln(1-z)<=z+z^2 for |z|<=1/4, the verified
gain, and the cap inequality [Q214 (214.4)](paired-sections.md).
After S=ceil(128(n+1)/gamma^2) rounds there cannot be L risks
of nonpositive cumulative gain: take V uniform on L such risks
and sum, contradicting nonnegativity from initial entropy
<=ln(Nq). Choose the first maximum of the cumulative votes at
each x over its q proposed images. At a covered address where
all wrong proposals lose to the true one the selection is
correct, even with repeated images. Thus there are at most
L+N 2^(-7e) errors. For poly(N) generation use common integer
denominators; after multiplying by the fixed rational factors
and clipping, use L times the sum of unclipped integer masses
as denominator, adding O(n+log(1/gamma)) bits per update.
All conditional draws can use integer rejection with (n+1)^2
attempts from a next-power-of-two range, with negligible total
exhaustion. The probability calculation used uncapped draws,
coupled to the actual trials up to the first exhaustion.

Here are the changes in the **printed** comparison of selected
indices at two original affine input addresses in [Q110](
sorted-mixture.md) Section 2. Use [Q134](component-probes.md)
for word output bits, at cost (E+1)2^o(n) per conditional
triple, and the linear cost XOR rule of [Q109](weak-reversible.md).

* To read one bit of A_v(u,0), multiplex J gated bits. For
  fixed v translate the actual input by (b_i,v) before the
  probe, a full permutation preserving the affine injection.
  Gate outside on the original low value equaling v. The
  terms are mutually exclusive. Include blank flags.
* For each fixed t-bit value a prepare the lookup
  u -> P(u,C(u)+a) by XORs of high equalities, at cost
  H poly(n) per bit. Choose among these by comparing M_i z
  with a, using z from the original cover probe. This table
  is **not repeated inside the J-way multiplex**. Thus even
  charging H 2^t instead of H is affordable. It is not a
  free lookup of P during execution.
* Equality, parity, membership, summing S bits by parallel
  full adders, then comparing scores and first winners use
  at most 1024 log(S+q+2^t+2)+O(log(n+2)) AND/NOT layers
  above the assembled bits. For instance the carry-save
  reduction uses <=4 log(S+2) rounds of <40 layers, followed
  by ripple addition on O(log S) bits; all q scores are in
  parallel. The two winners can be compared by an OR over
  ordered pairs.

A conditional triple costs at most four child copies per
Boolean layer. Hence a complete comparison costs at most

    2^o(n) (S+q+2^t+2)^2048 ( J(E+1) + H 2^t )
       <= N^(1-alpha/10).

Indeed log S<=2e+O(log(n+2)), J E<=N^(1-7 alpha/8),
H<=2N^(1-alpha/8), and 4097/10^7 < 1/8-1/10. Use Q110 bin
width b=floor(alpha n/1024); its literal sort U costs at most
poly(n) 2^(5b) N^(1-alpha/10) <= N^(1-alpha/12).
For k=e and d0=floor(k/100), Q110 (110.1) gives each required
conjugate of a low flip by P U^(-1), at cost

    poly(n) [ q(E+|U|+N/2^b) + L + N 2^(-7e)
                    + (q+1) 2^d0 N/2^b ] <= poly(n) N/2^k.

This includes boundary blocks and a single sparse even repair
per flip; every erroneous selected input spoils at most one
pair for that flip. Apply the [Q24 Section 2](orbit-copies.md)
assembly as in Q110 with tau=(P U^(-1))^(-1), obtaining P
after multiplication by U. Its bill including the sort is

    poly(n) (N/2^d0 + 2^(28 d0) N/2^floor(k/2)) + |U|,

below the announced length with slack for padding. These are
dependencies on the earlier internal compiler lemmas, including
Q24's D2 and D2.1 assembly, not independent recertifications.

Check the final word everywhere. Use the fixed dummy for all
failures in the comparison proof, and the original padded word
in actual generation, at negligible change at either endpoint.
For n>=2 use the larger of the announced length and s(n)+6,
padding by NOT pairs and, for an odd surplus >=5, by
X_1 CNOT_12 X_1 CNOT_12 X_2. Enforce the spare length before
padding. Use canonical enumeration at finitely many startup
sizes, empty at n=0 and the necessary separate parities at n=1.
This handles every tape as well as differing source lengths.

## 6. Exact ordinary-word question and converse

Although Section 1 only asks to issue from R and d, W_d has
an **exact** ordinary positive implementation on n wires.
For any supplied spelling Z of P, price L_Z=poly(N), apply
[Q134 (134.1)](component-probes.md) to each bit of M_i P
on the affine injection u -> (u+b_i,c_i). Put the required
linear output row first by an invertible linear change after
Z, skipping zero rows. The r low wires are the local register
in Q134; their actual initial state need not equal c_i. A
bit toggle on the 2^t data labels is an even collection of
2^(t-1) transpositions. Pair them and write each pair as two
triples, each enabled by the same probed output bit. Multiplying
all these toggles performs F_d exactly and is the identity on
the non-data labels. Finish with Z. Total price is

    L_Z + O(K t 2^t) (L_Z + poly(n)) 2^o(n).                  (215.6)

In particular:

* With Z=R, this fits 2^(10e) gates eventually, since
  log K=8e+O(log n). A procedure on arbitrary ordinary words
  of that size with (215.1) for their own action (probability
  over its coins alone), compared on the entire answer given
  both ordinary sources, would suffice. At each fixed seed
  the two enlarged spellings implement the same W_d. Use
  the split version of Section 1: take q fresh proposals
  on R itself for the cover, and on W_d the slice average
  is at least rho(1-E/H)>=rho/2 even if the E exceptions
  depend on d. This does not claim (215.1) at threshold rho
  after averaging over d. See the [review, Section 2](
  discovery-resume/xor-slice-audit.md). This usage has a
  larger source bound than polynomial in n.
* Conversely, given any solution of comparison B for the chosen
  polynomial bound with saving epsilon0, choose rational
  0<alpha<=min(1/4,epsilon0/2). Apply that solution **once**
  to R and take its exact output as Z. Apply (215.6) as common
  processing with independent d. Even counting all copies of Z,
  log of the price is <=(1-epsilon0)n+9e+o(n)<(1-alpha)n.
  This gives (215.1) with success one on every address and
  every tape and comparison of the whole (d,A), since R is
  no longer used after obtaining Z. No call on an enlarged
  source is required in this direction.

Thus the Section 1 task for some alpha is equivalent in existence
to B, up to the stated exponent changes and earlier internal
compiler lemmas. The converse only calibrates the task; it is
**not** an ingredient in the proposed positive direction. In
particular no obfuscation oracle or unproved security hypothesis
has been inserted.

**First open step.** Produce the single compared word of
Section 1 or the two split supplies. Printing (215.6) on the
given R achieves perfect hits cheaply but gives no comparison
proof. The sought construction is allowed to be substantially
wrong and can exploit the known spelling privately. The table
alone is not the proposed source of this procedure.

## 7. Exact finite check of the counting identities

On 146675c plus these drafts, Python 3.14.4, standard library,
no random seed, run from the root:

    python3 -B experiments/20261219-xio-direct/check_xor_slice.py

[Output](xor-slice-results.json). With two high blocks, four
low labels, two independent summands, p=1/2, a nonuniform
address law with missing rows and multiple rivals, enumerate
all matrices, shifts, labels and rows for t=1 and 2. First
compute each expected hit under the switch coins, then count
gains separately by starting with the live rival. Both drops
are exactly p/2 times the corresponding gains in both cases.
The mean orthogonal fractions are 25/32 and 43/64 as predicted.
These 532480 cases include 66560 repeated-address cases.
The check uses an arbitrary seed-dependent proposed label, not
a compiler. It only checks Sections 2-3, not the asymptotic
choices, the gate implementation or any security claim.
