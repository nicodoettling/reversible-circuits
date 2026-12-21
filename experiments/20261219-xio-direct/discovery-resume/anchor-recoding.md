# Two positions as a renewable memory

21 December 2026 on 146675c with direct drafts.
[Filter joins](filter-joins.md), [checkpoint](filter-joins-checkpoint.md),
[Q187](../word-filter.md), [Q188](../word-marginals.md).
An unconditional variant of (F2), **not** unrestricted coverage.
All constants, the meaning of true, execution order, and (F1)
are as in filter joins. This variant needs no growing word length.

## 1. Arbitrary renaming of states at every cut

Identify n-bit strings with GF(2^n) in a public binary basis.
A field model can be built by trying monic binary degree n
polynomials and testing divisibility by all monic polynomials
through degree floor(n/2), in poly(N) by finite field existence.
Let C be the sharply two-transitive group of maps z -> az+b,
a nonzero. The unique map sending one ordered distinct pair to
another has slope the ratio of their differences. Use the
alphabet

    A = C G C,    |A| <= N^4 |G|,

identifying equal permutations by tables. Use exactly H tokens.
Print a canonical implementation of each by binary elimination
(swaps by three CNOTs, row additions by CNOT, shifts by NOT)
and one letter of G. The total price O(n^2 H) is below L
eventually. The alphabet contains G and is closed under both
actions of C. Initialize uniform on A^H. Put

    T' = 16(H ceil(log2 |A|)+n^2).

Use the raw trajectory LP of Section 2 of filter joins with
single tokens, fixed order at least ell=2+q for any fixed q>=1.
Here q counts extra inputs, not block length. Fix two distinct
named inputs once. Every old generator carries just their
positions s. Let i denote the old selector, r_i its scaled
lift, theta_i its mass. At every cut j take Z_j to be the
current positions of these two names and q further names X.
Coalesce duplicates. Permit a different X per selector.

At each interior cut choose **any** function phi_j(i,Z_j)
into ordered distinct pairs. Let K_j be the unique element of
C taking the first two positions of Z_j to that pair. At the
boundary cuts use identity, so phi is the physical pair there.
Replace token a_j by

    b_j = K_j a_j K_(j-1)^(-1).

The choices telescope on every true path, separately for
each i. The emitted pair before b_j is exactly
Y=phi_(j-1)(i,Z_(j-1)); after b_j it is b_j Y. This last
rule alone updates the generator. **Neither i nor X nor the
renaming table is needed by the generator.** Thus transitions
on emitted letters have width at most N(N-1), including after
repetition. Q187's square-score calculation tracks two more
inputs. The physical letters and scores can equivalently be
computed token by token. The likelihood of the new generator
as an old one is evaluated on actual raw pairs and tokens.

## 2. First earn information, then pack it

Fix any scaled feasible lift and use base-two entropies. Write

    H0 = sum_j H(a_j | i,s_(j-1)) <= old(r),
    HX = sum_j H(a_j | i,Z_(j-1)),       Delta = H0-HX.

For each positive selector fit its empirical generator D_i
on the raw pair. Run (F1) on every such generator. Unless one
succeeds, there is a choice of X with

    Delta >= q - log2(1 + 2^(q+1) q p).                       (A1)

Indeed for each i the richer generator fit to Z sends all
the tracked names to their true endpoints almost surely.
The KL from it to D_i equals the conditional entropy saving
on that copy, by deterministic position update and induction
on marginals as in (F10). Thus the saving is at least minus
the log of the D_i probability of getting all X right. Average
over q independent uniform names with replacement. Jensen
gives a lower bound of

    -log2 E_(D_i) [ (fraction of correct full endpoints)^q ].

The fraction is at most (1+S)/2. The q-th power of this last
quantity as a function of S has derivative at most q/2.
Failure of (F1) gives E|S|<4p. This proves (A1) by averaging
over i. Even a common X chosen by enumeration suffices.

For the newly fitted generator with emitted positions Y put
Hnew=sum_j H(b_j|Y). With W=(i,Z_(j-1)), exactly

    Hnew = HX + sum_j [ I(b_j;W|Y) - H(a_j|W,b_j) ].           (A2)

Indeed Y depends only on W and b_j only on W,a_j. Thus the
debit is information in the **emitted** token about the hidden
state, less a credit for identifying different raw tokens.
In particular there is no separate per-step selector charge.
The selector is included in W, including at the first step
where Y is constant. One cannot silently remove it from W.

A constructive coarse rule gives the N(N-1)-1 heaviest W's
distinct pairs and maps the rest to the remaining pair.
If the spill mass at the cut is e, H(W|Y)<=e log2(m N^ell)
there, where m is the number of selectors. At the initial
cut use H(i) instead. These are upper bounds for the debit.
For a diffuse example with zero actual emitted cost, take a
fixed genuine word and change frames by independent uniform
elements of C at every interior cut. Assign constant pairs
at those cuts. Uniqueness cancels the independent frame
changes exactly. This illustrates (A2), not a new source
guarantee; the raw pair already suffices in this example.

## 3. Simultaneous test and remaining gap

At each visited lift of the game in filter joins, try every
common X. At each cut try at least the raw pair, a constant
pair and the heavy-state rule. Include any polynomial menu
generated from this lift. Minimize Hnew over chart sequences
by shortest path (each cost uses just adjacent rules). This
also works for any polynomial list of selector-dependent X
profiles. Evaluate (F1) on the raw empirical laws and the
winning empirical emitted law. The empirical laws are for
exits only. For the game reply round as in Section 6 there,
replacing h_T by H and the block alphabet bound by |A|.

There is a support detail for selector-dependent recodings.
One price vector now lives on **all m copies** of the LP.
Do not sparsify it by Caratheodory on that product. Instead
keep every reply with weight 1/J0 in the comparison. Before
the next game **for each old selector separately** reduce
its convex combination of rounded new prices on its own
unscaled LP by the basic solution method of Section 6.
This alone would multiply support by m. To avoid it, use
the following alternative common sparsification, in place
of those separate reductions.

For any deterministic true path and i, each response has
total loss in [-B,B], B=O(H(b+log |A|+1)), with b the table
precision. Sample J independent responses from the computed
mixture with replacement, where

    J = ceil(2^20 B^2 (H ceil(log2 |A|)+n^2)).

Use exact uniform indices by taking J0 a power of two rounded
up in the regret algorithm. By the bounded independent sum
inequality, for each fixed path and i the probability that
the empirical mean exceeds its old mean by 1/32 is at most
exp(-J/(2048 B^2)). This follows also by bounding the second
derivative of each centered log moment generating function
by B^2 (variance under tilt). Union over <= J |A|^H tests
and T' rounds conditionally gives total failure <2^(-n^2)
eventually. The support resets to J every round independent
of the old list size. This version is **randomized, table
only**; a failed sample never certifies a false score.
For selector-independent charts use the deterministic
support reduction in filter joins directly.

Concretely continue if the LP maximum of the mean rounded
loss before sampling is <=-1/8. With e0=1/256 as there, on
the good event the mean true loss of the sample is <=-1/16
on each deterministic test. Some new component gains that
many bits on an equivalent true path. Thus T' continuations
are impossible. Otherwise at **some visited lift** the best
tested Hnew is >=old(r)-1/4: if not, the regret estimate
with rounding gives maximum <=-1/4+6e0<-1/8. This does not
use a minimax identity for menus chosen adaptively from r.
One can print the offending lift to small tolerance by
retaining one maximizing the observed reply loss.

Consequently a stop here without score exit forces on that
lift, for every tested X and packing, the sum in (A2) to be
at least Delta + old(r)-H0 - 1/4, in particular at least
q-1/4-o(1) for the choice in (A1). This is a fixed-width
alternative for unrestricted inputs. It does **not** prove
one can always pack that cheaply or sustain the gains. The
algorithm returns only measured words or blank; the small
sampling exception affects this progress statement only.
For the Q186 transfer one must still prove mean absolute
score >=2p, allowing for that exception if used.
