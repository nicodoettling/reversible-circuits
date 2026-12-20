# Aggregate columns: public incidence lift and simultaneous hit bounds

20 December 2026. [Checkpoint](aggregate-columns-checkpoint.md).
[December B](../plan.md), [Q9](../common-affine.md),
[paired columns](paired-columns.md). **Keep, partial.**

* **Proved:** An exact publisher comparing on aggregate equality
  alone, with an explicit price depending on a public incidence
  cover. It works in binary, with overlapping error contributions;
  no separate equality on each contribution is required.
* **Conditional reduction on precisely Q9's two independent
  comparisons:** a change of pad and a common linear lift leave
  only simultaneous hits of at least two distinct perturbations,
  at most O(M/k) exceptions per row on both sides except with
  negligible probability. The extra dense dictionary has height
  at most 2^(.55 b). There is also a fixed higher-order version.
  This rate statement does not need the incidence-cover condition.
* **Unresolved:** a subtable total price for unrestricted incidence.
  Small load at one address does not prove the cover condition.

Use N=2^n, a=floor(h/2), b=ceil(h/2), n/4<=h<=n, I=2^a,
M=2^(b+o(n)), rightmost-first whole five-state programs. All
linear operations are over F2. Only explicit forward expansions,
known bit tables and public linear maps are used.

## 1. One common quotient, with variable block prices

Write the complete bit table as B. Fix a binary partition tree
on the M addresses, for example prefixes after a public ordering.
For each node S of size L fix any public row space D_S on S, of
dimension r_S. A finite polynomial-in-N menu at each node works
too. Trees, spaces and menus must be common, not choices based on
individual supplied flags. Use **one** space for the sum of all
contributions at that node. In particular it need not be the
direct sum of spaces on smaller sets.

Let u=min(I,L). Use consecutive groups X of u original rows
(powers of two here). Project every row of B[X,S] onto D_S
using fixed pivot columns; write the complementary matrix as
R_XS. The projection coefficients are stored against the same
public basis on every X. Factor R_XS by its first independent
columns in index order and their coordinates. This is the
deterministic part of paired columns with the vertical size one,
but applied to the **aggregate**, after restriction. Charge

    c(S) = (I+L) r_S + sum_X (u+L) rank R_XS.                (1)

This includes the basis of D_S. A literal alternative costs I L.
At each node choose the least of the direct options and the
sum of the best child prices; fix all ties publicly. The choice,
row factors, projected coefficients and residual factors are
identical for identical B and public inputs. There is no need to
choose the same factorization of the original sparse contributions.
One can also simply use rank B[X,S] on each rectangle and charge
(u+L) times that rank; (1) allows shared basis storage.

For literal programs, for each rank term AND its row lookup with
its column lookup, both zero outside their chosen indices. Sum all
terms by XOR, including the common-basis terms. A lookup on an
arbitrary index list of length f takes poly(n) f letters by equality
tests on the original bits, not a length-M scan for each small S.
Use Q9 Section 6's whole-product conversions, mapping true to the
same double transposition before concatenating the XOR terms.
This costs poly(n) times the selected charge plus poly(n) for the
empty case. Metadata need not be printed separately. All work is
bounded poly(N). One can set a fixed length cap, issue a common
dummy above it and charge that event to correctness. The outer
Q9 verification and fallback are still required. Zero spaces,
zero residuals and singleton nodes need no special promise.

### A sufficient incidence inequality

Suppose the ordinary supplied row is an explicit sum of templates

    B_ij = sum_alpha v_i,alpha F_alpha(j)
            + sum_C e_i,C f_i,C(j),    e_i,C = product_{v in C} e_iv,

where the e_iv are independent Bernoulli(k^(-1/2)) over i,v,
and C are nonempty sets. The first term restricted to S is in
D_S. All the second terms have public possible supports, and
any terms already contained in D_S can be ignored. The f may
depend on the other row data. For each S choose a public family
of nonempty subsets T covering the remaining incident C in the
following sense: for every such C some T is contained in C. Set

    q_S = min(1, sum_T k^(-|T|/2)).

It suffices that a cover be exhibited for the *bound*; the
publisher itself uses (1). For example take every distinct pair
needed once, or take a few shared vertices and only the pairs not
hit by them. This counts a repeated cause once, not once per
address. The event that any T fires has probability <=q_S for
each row by the union bound. It contains the event of a nonzero
residual row and is independent across rows for fixed public
incidences chosen before the perturbations. Do not condition on
the programmed V. For u rows the exponential moment at 1 of
the number firing is at most exp((exp(1)-1) u q_S). Hence
simultaneously for all the fixed polynomially many rectangles
and menus, except with probability poly(N) exp(-n^2),

    rank R_XS <= min(u, 2 u q_S + n^2 + 1).                    (2)

The extra one even allows an arbitrary replacement of one row
on the whole table, with no restriction on its pad noise. For
spaces depending on V, use (2) only when the deterministic
implication from the fixed firing events still holds for every
V. In particular enlarging the space cannot increase the
dimension of the image in the quotient.

Thus a sufficient condition for a saving is a tree partition with

    sum_S (L/M) min(1, (r_S+n^2+1)/u + q_S) <= 2^(-Omega(b)).  (3)

Indeed divide (1) by I L, use (I+L)/(I L)<=2/u and
(u+L)/L<=2, then minimize also against the literal option.
This permits different covers at different scales and arbitrary
overlaps before restriction. For example, on a block of length
2^(.8 b+O(1)), r_S<=2^(.55 b), a family of remaining incident
terms all meeting <=k^(1/4) vertices gives q_S<=k^(-1/4),
regardless of the number of other indices paired with those
vertices. The bound also allows a total 2^(-Omega(b)) fraction
of literal columns. This is a sufficient example, not a claim
about the dependency lists of a generator.

## 2. Concrete lift on the ordinary Q9 data

Keep Q9's d, m=floor(b/(512(d+1))), k=2^(8m), w=2^floor(b/2).
The following is issuer preprocessing on the given ordinary
data, with access to the actual sampled row coins. It does not
require deriving any seed or flag representation from B.

Each address has a public list of <=d raw light positions. Use
distinct positions even if a formula repeats a bit. In addition
to Q9's heavy inputs, put all light positions occurring at more
than M/k^2 addresses into the base variables. Use their actual
sampled bits, not noiseless substitutes. This adds at most d k^2
variables by incidence counting and does not change how Q9 drew
the seed. For the other light positions substitute A_v s_i+e_iv.
Expand each given local truth table, reducing Boolean powers.
Collect terms as

    sum_{C,J} e_i,C x_i,J F_CJ(j),                               (4)

where x_i denotes the new base variables (private inputs, heavy
bits and the ordinary short coefficient vector), subscript J
denotes their squarefree product, and |C|+|J|<=d. The number
of base variables is O_d(k^2) eventually. The coefficients F
are public and can be generated by distributing the products;
no private topology or choice of a true evaluation path is used.
The possible incidence set S_C consists of addresses whose light
list contains C. In particular sum_C |S_C| <= 2^d M.

Put all templates F_CJ for either of these choices in a **single**
base dictionary:

    |C|<=1,    or    |S_C|>=2^floor(b/2).                        (5)

There are <=1+w+2^d M/2^floor(b/2) selected C. Even paying
(O_d(k^2)+1)^d columns of coefficients per C the height is

    2^(b/2+o(n)) k^(2d) <= 2^(.55 b)                           (6)

eventually, including a constant number of copies and extra
Q9 pad rows. This uses 2d log2 k <= b/32. The unrestricted H0
can also be retained. The many overlapping S_C do not require
separate restrictions of all base rows. A low-rank binary base
alone costs poly(n)(I+M) times its height by Q9 Section 6.

All remaining terms require at least two distinct perturbations
at the same address. Each omitted C occurs at fewer than
2^floor(b/2) addresses. Use the actual parity of omitted terms
for the residual bit, not the OR of their supports. The latter
is used only to bound the price. This gives concrete spaces in
Section 1 by restriction of (5), with optional additional local
templates. For instance one can include on S all terms not
meeting a prescribed small vertex cover, charging the actual
dimension of their combined space on S.

### Simultaneous per-row bound

Let L0=ceil(M/k^2). At most L0 light lists contain any one
remaining index. For a fixed row put Y_j=1 if at least two
remaining light positions at j are perturbed. Its mean is at
most c_d/k with c_d=binom(d,2). Color the address intersection
graph greedily using D=1+d L0 colors: each list meets at most
d L0 others. On each color the Y_j are independent. If the
color has f addresses, the same exponential moment bound as
in (2) gives a count <=2 f c_d/k+n^2 except with probability
exp(-n^2). Summing over colors and all rows gives

    |residual_i| <= 2 c_d M/k + D n^2 <= (2 c_d+1) M/k         (7)

eventually, except with probability I D exp(-n^2). This works
before conditioning on any list cap. The sum of n^2 slacks is
small because k grows as a fixed positive power of N. The rule
also covers constant positions and repeated occurrences.

With the original Q9 pad the alternate row still has Z, not
the bound (7). For (1)-(3) this is immaterial: there is only
one such row and equality of B is exact. The next variant is
for retaining a sparse-list task on **both** sides.

## 3. A matched local pad, with no new comparison premise

Let P be Q9's fixed composition of the independent local Boolean
generator, on w bits truncated to M. Use its public dependency
lists, with d large enough for both P and the original encoding
(Q9 already allows this). Take a fresh uniform w by k binary W
and a uniform M-bit V. For the alternate dictionary form (4)-(5)
also for P(W theta+Z), with independent Bernoulli(k^(-1/2))
perturbations Z on the w positions. Treat high-fanout positions
as extra actual base bits as above. Include both public
dictionaries and V in a fixed order on **both** sides; ordinary
rows use only the ordinary part. The alternate row uses the pad
part and coefficient one on V. Its residual obeys (7) with
failure <=D exp(-n^2), independently of the need to bound the
ordinary lists. No pad row coins are used to form its public
dictionary.

Here is the full change for one selected row i, before cap
charges. Use Q9's ordinary independent binary decision gap eps_L
at k with <=M samples and generator composition gap eps_G at
the enlarged nonuniform sizes.

1. With the ordinary row data known, replace V by B_i+P(U)
   for uniform w-bit U at cost eps_G, then by
   B_i+P(W theta+Z) at cost eps_L. In the first step XOR by
   known B_i maps a uniform challenge output to a uniform pad.
   In the second, apply P to the supplied string paired with W.
   Both tests use only the ordinary issuer, which needs neither
   theta nor Z. All dictionaries and other rows are recomputed
   in this context.
2. With both forward samples now generated directly, the alternate
   row computes exactly B_i since V+P(W theta+Z)=B_i.
   The one comparison still required for a general short issuer
   is between these complete publications, given the supplied
   data, with gap beta. This is a task, not a new assumption.
   Section 1 gives beta=0 on the common public schedule when
   using its capped table-only issuer; its missing guarantee is
   then the price event, not privacy.
3. Use the alternate issuer only. All dependence on the original
   selected row is through B_i in V. Replace its ordinary light
   seed by a uniform string at cost eps_L, as in Q9. Include
   the original A, generate the other ordinary rows directly
   and generate W, theta, Z independently in the test. The
   additional high-fanout treatment of Section 2 was only an
   expansion convention: no original selected-row coefficient,
   true seed component or list check is retained. Replace the
   original generator outputs used in B_i by independent bits at
   cost eps_G. Q9 Section 3's perfect encoding now identifies
   the law for the two equivalent sources, even in V. Reverse.

For example if the issuer has simultaneous failure eta on the
ordinary capped law and the comparison beta on the uncapped
draws with the common cap convention, a conservative bound for
q0 fresh scalar publications including Q9's verification is

    q0 [ 2(eta + I zeta)
         + 2 I (2 eps_L + 2 eps_G + beta + 2 zeta) ],
    zeta = D exp(-n^2).

Here one may charge the two selected-list failures outside beta
when the supplied comparison is proved only on good inputs.
Unchanged overflow uses the same dummy. Never carry the old cap
bit into Step 3. All constants are uniform in the indicated Q9
range; the additional pad generator uses fresh independent input
coins, not independent assumptions on overlapping outputs.

**Higher-order option.** For any fixed t>=2 take
w=2^floor(b/(2(t-1))), increase Q9's fixed composition count
until its output is long enough, then fix its resulting d>=t.
Take m=floor(b/(512 t (d+1))), k=2^(8m). Use threshold M/k^t
for moving positions to the base and |C|<t in (5), keeping
the repeated-set threshold. There are O_t(w^(t-1)) small sets
and O_d(k^t) base variables, so (6) still holds. In (7) use
binom(d,t) k^(-t/2) for the mean and D=1+d ceil(M/k^t).
This gives O_d(M k^(-t/2)) per row on either side. All generator
and decision sizes remain fixed positive powers of N under Q9's
quantitative conventions. Since d and k change, this is a
simultaneous-hit simplification, not a claim of monotone savings
as t increases.

## 4. Boundary of the result

For the original t=2 parameters the paired-columns price now
admits an aggregate test (3) and the raw residual comparison can
be limited to low-multiplicity, simultaneous-hit templates.
Neither implies the other. In particular at one address the
hit bound O(1/k) does not give O(1/k) for a whole block: the
cover might charge a distinct pair for every address. Cutting
into small blocks then costs the restricted base dimension at
each block, and r_S=L pays the literal price even with no
residual. No universal incidence saving follows from (6)-(7).

**First open step:** on the ordinary and matched-pad data above,
issue the lifted base plus these remaining simultaneous-hit lists
with complete comparison at total length 2^((1-xi)(a+log2 M))
for some fixed xi>0. A sufficient purely combinatorial alternative
is a common partition with (3) or the sharper actual price (1)
except with negligible ordinary failure. The lift and the pad
change alone do not discharge that step.
