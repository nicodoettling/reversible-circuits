# Q153. Choose the actual publication, not a common system

21 December 2026 on 146675c plus these drafts.
[Contract](plan.md), [four-stream transfer](constructive-resume/four-stream.md),
[one-sided rule](constructive-resume/projected-masks.md),
[Q152](last-fit.md). **Author proof of a new positive issuer, exact
utility and finite comparison bound. Unrestricted B remains open.**
All calculations concern construction and coupling, not security tests.

## 1. Inputs and proposed algorithms

Retain the four-stream leaf's F, the one-sided rule's parameters
M,T,r,u,k,p,D,C0 and ordinary binary input at k, and the same
positive five-state programs, with the global and batch prices of
projected masks Section 8. The required comparison is still of
*everything issued* including corrections and masks if retained,
on iid uniform keys and a uniform independent designation t given
to the test with all keys. Later compilation to the final n-wire
words and amplification still require the other interfaces in the
four-stream transfer. A small constant here is not a bound for
the final word without those steps.

Draw a polynomially bounded number h>=1 of independent banks with
fresh helpers and masks, conditional on the same r actual inputs.
Use Q152 Section 1. In Real all slots are genuine; the selected
slot in Sim has fair responses in **all** banks. As before Sim gets
Y_t, not s_t. In particular U can be generated in every bank.
Neither issuer prints a list of banks. There is no physical h
factor in the word length.

Fix a total polynomial-time proposal routine at each designation t.
It sees the public fields, all actual answers Y, companions' keys,
helper and companion projection coins, never the projection coins
or key at t. It returns a polynomial list of *literal* publications
and nonnegative rational weights of polynomial bit length.
Validate the format and the exact joint answer on all r M cells
before admitting any item; discard failures. All permitted
postprocessing including uniform padding, selection among solved
columns, overrides and erasure of unused fields precedes comparison
of items. A different bit string is a different item, even if it
evaluates identically. Combine duplicate items by summing weights.
Allow a specified nonnegative weight on a special failure symbol
too. Normalize positive total weight to one **including** this
weight. On empty total weight use unit mass on failure. The private routine can
include accessible random tapes in the bank draw; for the proof
fix them before its final distribution is formed. Require a common
polynomial size bound on the resulting lists and calculations.

For example, in each bank run the Q152 solver **with test t erased**.
Use just its highest successful price, or propose the different
successful printed results over all prices, with a specified weight
rule. One can try different indexed layouts without placing their
union in the word. Sim must be able to do all this without t even
on arbitrary supplied answers. Do not select among trials by
comparing to a filled-in t or to a known Real output. In particular
the empty-list branch is total. A variant can use proposals that
ignore several slots, including t, for any public polynomial list
of such sets. There is no guarantee of consistency then; explicitly
check for it and validate all readings.

For a fixed populated draw w let p_t(c) denote these weights for
each *successful* string c. These distributions can be computed
inside Real even though Real has no designation: just evaluate
the erased-test proposal routine for every t with its proper
view. All are computed with genuine shared fields. No claim is
made that they are independent. If the proposal coins are not
public, Real can couple them arbitrarily across the routines so
long as each marginal is the one accessible in that call of Sim.
The same is true of private tie choices. Keep all such choices
private; they are not extra fields supplied at the ordinary switch.

* In Sim at t sample its proposed distribution; use the bounded
  dummy in the failure case.
* In Real sample the center distribution below on verified
  successful strings. If **no** proposal in the entire union is
  valid, use the fixed bounded clear fallback with actual keys.
  Thus Real is exact on every tape even if no estimate succeeds.

Unlike always emitting Real's own fit, this rule may choose an
item emitted only by some of the erased-test computations. Real
can check those items directly. It never needs a selected *true*
designation and does not print which vote won.

## 2. Optimal conditional choice for this coupling

For each c sort its r proposed probabilities in decreasing order
p_(1)(c)>=...>=p_(r)(c), inserting zeros. Put

    m_j = sum_c p_(j)(c),
    loss(w) = (1/r) sum_(j=1)^r max(0,1-m_j).                  (153.1)

An empty union gives loss one. For a nonempty union the largest
achievable mean overlap with an arbitrary single Real distribution
q on its strings is exactly

    max_q (1/r) sum_t sum_c min(q(c),p_t(c)) = 1 - loss(w).      (153.2)

Indeed the sum over t is also the sum over j. For every j the
overlap summed over c is <=min(1,m_j). Let j0 be the *largest*
j with m_j>=1, taking 0 if none. For 0<j0<r start with
q(c)=p_(j0+1)(c) and increase entries in fixed order up to
p_(j0)(c) until the mass is one. When j0=r use the zero vector
as lower bound. If j0=0 extend the vector p_(1) to mass one
arbitrarily on the union. These choices simultaneously attain
every bound: for j<=j0 they are coordinatewise below the j-th
vector, and above it for all larger j. This also handles ties
and distributions with failure. Thus the loss bounds the
conditional joint total variation including the designation.
It is exact for this fixed-draw coupling if failures are distinct
from successful strings. It is not a lower bound against other
couplings, nor a need to disclose w.

All rational operations have polynomial bit cost by using a
common denominator (the product suffices). Implement each final
draw with finitely many fair bits by rounding its cumulative
endpoints down to a grid with step <=2^(-n^2)/(L+1), L a public
upper bound on the union size plus one. This costs <=2^(-n^2)
total variation per draw; all generated Real strings remain valid.
No work or draw time depends on an unbounded stopping rule.

## 3. Whole comparison and price

In the intermediate comparison use genuine projections everywhere
but run the proposal sampler at t with its correct restricted
view. Couple final distributions as in (153.2) before rounding.
Conditioning for the inequality is in the proof only. The test
can retain the entire input vector and t. With the proposal sampler
now in force, replace just the selected responses in every bank,
one projection at a time. The ordinary comparison supplies a
matrix and response; translate the latter by the actual s_t in
the reduction and regenerate the whole restricted proposal rule,
including its *validation and normalization on the other banks*.
The erased routine never needs the corresponding projection
witness, regardless of earlier decisions. On the fair branch
there is no dependence on that key except through the supplied
Y_t. Only this routine, not the center computation requiring all
views, runs during these changes. Thus at enlarged polynomial size

    beta <= E_w loss(w) + 2^(1-n^2) + h T eps_L.                (153.3)

There is no division of an ordinary term by an acceptance
probability. The cost of the empty branch is already included
in (153.1). The actual answer error in Real is zero. When the
one-bank Q152 candidate at zero is included if needed, even one
jointly clean bank makes *every* proposal list nonempty in the
genuine comparison, except for any further intentional filtering:
a unit accepted by all tests is accepted after erasing any one.
This says nothing about overlap of successful prints.

The polynomial amount of private trial work costs no additional
global or batch option. Keep a single fixed layout as in Q152,
including a clear fallback indicator and disabled fields padded
identically in every candidate. A union of different physical
layouts is allowed only if its chosen item has a common public
format and its final cost is bounded in that format. Even the
trial index need not be printed. All individual candidates here
use the same tuple of public dimensions. Bounded polynomial
computation includes checking all cells by their programs.
No hidden transcript is passed into a later step. The ordinary
terms, other dependencies, original alphabet, finite cases and
asymptotic costs in the conditional transfer are unchanged.

## 4. Two concrete uses

**No regression on the one-bank criterion.** With h=1 and one
deterministic Q152 last-success proposal per designation, Real
chooses a most frequent valid publication. The loss is one minus
the largest fraction having that literal publication. On Q152
Real success all its designations outside Bad propose precisely
the same string, so

    E loss <= M ((r+1)Dp)^T + E[|Bad|/r].

It can be strictly better to count actual publications: distinct
consistent subspaces can force the same first solution, and a
large group of erased computations can agree on a different
accepted solution than the unmodified calculation. No singular
space equality, even with Real's own space, is necessary.

**Occasional shared successes suffice.** Suppose each bank
independently, conditional on the whole input vector, gives
one eligible string c_t or abstains at each t. A concrete
eligibility test is the actual repair cap at a *fixed high price*
instead of descending to zero. Use the first eligible string per
t over h trials. In one populated bank, for i,j put

    a_ij = Pr[at least one eligible],
    b_ij = Pr[at least one eligible and the two results differ],

with an abstention different from every valid answer. Conditional
on inputs these are ordinary probabilities over shared masks
and accessible proposal tapes. For a_ij>0 the probability that
the two first eligible outputs do not agree on a valid string
is at most

    (1-a_ij)^h + (b_ij/a_ij)(1-(1-a_ij)^h).                    (153.4)

This is the first nonempty trial decomposition. A split might
later be repaired, so only an upper bound is asserted. At a_ij=0
use one. For a fixed draw, if k_c designations choose c then
sum_c k_c^2/r^2 <= max_c k_c/r. Thus the expected mean of
(153.4) over uniform independent i,j, including equal indices,
bounds E loss. This does not require the issuer to recognize
a jointly successful trial. For example, an inverse-polynomial
lower bound on a_ij and a small b_ij/a_ij outside a small set
of input and index pairs suffice, even when **most individual
calls abstain**. Failures on exceptional pairs cost their mass.
A success bound averaged only over input keys need not amplify,
since the keys are reused across the h trials.

The two uses can be tried separately. Pooling arbitrary extra
successful strings with equal weights need not improve (153.1).
In particular inventing an easily shared failure symbol does
not help; only exact complete outputs receive overlap credit.

**First remaining step.** For the four-stream distributions find
a proposal rule with E loss <=1/(32 C0), or show the corresponding
average in (153.4) suffices. Neither has been established. These
are finite construction goals, not new hardness assumptions.
The rest of the comparison B proof still needs the transfer and
its separate stated inputs. No security test or hardness assessment.

## 5. Checks

At 146675c plus the drafts, Python 3.14.4, standard library,
deterministic, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_publication_center.py

[Script](check_publication_center.py), [counts](publication-center-results.json).
The sorted overlap and constructed center equal the exhaustive
optimum over grid measures on 8,707 small menus, including
3,060 with partial abstentions. In 256 nonempty cases m_1<1.
One and four trials each used all 495 joint laws of denominator
four on two responses plus abstention. The upper bound was strict
in 313 four-trial cases. These are finite checks of the coupling
arithmetic. The [role review](constructive-resume/center-audit.md)
checked the pointwise subprobability argument and the filtration;
the optional explicit partial-abstention syntax was added later.
