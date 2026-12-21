# Q186 audit: from a weak uniform bit to the two price levels

Role 2 on 146675c with direct drafts.
[Q186](../uniform-word.md), [Q185](../sparse-routes.md),
[Q134](../component-probes.md), [plan](../plan.md).
**No blocking error found in Q186 Sections 1-6**, using
Q185 as the separately reviewed routing lemma. This is not
a second review of the internals of Q185. See
[a new issuer](word-counter.md) for positive partial progress.

Use the December B contract: each fixed polynomial original
input bound, positive NOT/CNOT/Toffoli on n wires, distinct
wires with unordered controls, rightmost gate first, N=2^n,
exact everywhere on every tape, same n wires, eventual
length 2^floor((1-beta/80000)n), bounded poly(N) generation,
negligible-in-N comparison on complete public outputs given
both equivalent spellings including unequal lengths, uniformly
at nonuniform poly(N) size and poly(N) fresh calls.
Here 0<beta<=1/128 is fixed rational and

    r=floor(beta n), d=floor(r/2^28), p=2^-d,
    H=2^(3r), L=2^(floor(n/2)-5r).

## 1. Actual inputs and score

For fixed t0, A(u,t0) is an affine injection even though
there are r pinned local wires. Q134 Section 1 applies with
that r to one original bit or one reversed-source bit.
A fixed flip on all r-bit patterns needs 2^(r-2) pairs of
swaps, hence 2^(r-1) triples. Importantly the argument used
by every probe has **t0**, regardless of the live t. The
conditional triples restore u, so the complete flips compose
as XORs and implement the shear for every input. The
2^r slot positions, n bit choices and <=2^r repetitions
per position give log cost <=2r+o(n)<3r. For fixed source
bound this charges even varying literal lengths. H<L
eventually, but using the resulting U as a response has
no comparison justification.

Taking the polarity once per full response is legal: compare
the designated bit with the actual last output on all (u,t).
Then XOR the **input** last bit to read the shift. The
oriented mean over uniform addresses is exactly the original
absolute signed correlation. With a blank the new fair
constant has conditional mean sign zero. Thus the hypothesis
averaged over the constructed U suffices and yields mu>=2p;
it need not hold separately at each M or u.

## 2. Conditional averages and masks

For fixed x and any given affine r-flat through it, every
compatible A has exactly one u identifying that row.
Each such A has the same prior probability, regardless
of which x in the flat is specified. In the experiment
with A and u uniform, compatible (A,u) also have equal
weight. Thus the function on flats used to form g0 is
the very same conditional average of g for all points
of a flat; its uniform mean is mu. For the uniform
incidence operator D (points to flats), D*D has diagonal
2^-r and constant off-diagonal (1-2^-r)/(N-1). The centered
squared norm of D*, equal to that of D, is
(N 2^-r-1)/(N-1) <= 2^-r. This proves (186.2). The
exception count follows by Chebyshev at gap p. At a
typical point the probability of g>=p/2 is at least
(p-p/2)/(1-p/2)>=p/2. One must not replace the mean
over A by a guarantee on all of that point's rows.

Write (u,t)=A^-1 x. For each fixed x,A and output bit
b, M+e_(t,b) is uniform. Conditional on it, t+delta is
uniform, and the fresh coins have the original law.
The true label of the selected response is B(A,M,u)+R(x)_b.
In the companion read the input last bit to XOR away
is the last bit of **t+delta**, not t. The mask position
is still indexed by t. Up to the actual sign B the mean
correctness is therefore g(A,u). The full affine address
precomposition uses the live t even on a branch gated
by t=s. Replacing it by a fixed s would in general
break injectivity. With the live convention the map is
bijective even on branches not taken, so any Q185
injection remains an injection.

For the guessed-sign list, never condition on c. For a
fixed nonzero a, the corrected bit in the analysis is
a function of M(a) and its fresh randomness alone once
A,x are fixed, because a dot c=B(A,M(a),u). Distinct
nonzero binary a,a' have rank two, giving independent
uniform masks. Even with accidental equality of their
realized masks the procedure uses fresh coins. Hence
pairwise independence and the variance bound apply for
a fixed bit. With g>=p/2 the error is <=4/(K p^2) and
the sum over bits is <=1/32. The correct c may vary
across x, which is expressly allowed at the Q185
interface. A trial works at a typical x with probability
at least (p/2)(31/32)>p/4. The union loss from T trials
is <=N exp(-T p/4). Take separate forward and inverse
lists and use bijectivity to add the two exception counts.

The actual-sign reader for V uses independent A,M across
draws, hence independent signed votes of mean g0(x) at
fixed x,b. The bounded-sum tail is at most
exp(-T' p^2/2) for a tie or error, so the union over nN
costs negligible probability. Neither proof needs
independence between output bits within the same draw.

## 3. Price, identities and comparison

With alpha=beta/4, Q185's h=floor(alpha n/2^18) is
floor(beta n/2^20), so h>=256d. Minimality of l gives
K+1<=2(128 n/p^2+1), hence log2(T(K+1))<=3d+O(log n)<h
eventually. All individual bit prices are for arbitrary
injective affine precomposition and a specified triple
on any local register of at least three wires. Q134
provides these on the active words. The precomposition
maps for literal controls and slot gating cost poly(n);
XOR via a repeated conditional double swap adds prices
rather than multiplying them. To turn its result into
a triple commute with a fixed triple meeting its support
in one point, then relabel. Eight local labels suffice.

The O((K+2)^200) majority multiplier uses binary-depth
carry-save counting: under triple reduction the excess
of the number of rows over two shrinks by 2/3, a full
adder needs <=16 binary AND/NOT levels, and final carry
and threshold comparison fit the 100 log2(K+2)+O(1)
depth budget. Its leaf price C includes the entire
slot scan. The cheap bound has log price
<=n/2-4r+400d+o(n), less than n/2-2 alpha n eventually.
The large reader's single B table costs poly(n) 2^(n-r)
per bit even under noninjective projection onto u:
control on each true u by an affine equality. This
must occur once **outside** slot selection. Thus the log
price is <=n-r+400d+o(n)<n-alpha n. The two exception
charges 2 N 2^(-r+2d) and N 2^(-r+2d) fit
N^(1-alpha/50). Only the former class of readers enters
Q185's enumeration. The output exponent there is
1-alpha/20000=1-beta/80000.

For comparison, all charts, shifts, basis masks, completion
indices and calls can be scheduled first. U spellings are
formed separately from the original spellings, and are not
later data. After fixing common coins any one switched call
has two legal equivalent inputs. Given the two originals as
advice, either setting of every other call is simulable
with fresh private coins. The test can recompute orientation,
all masks and references, descriptors, postprocessing,
verification and complete literal expansion. Its size and
the total call count are poly(N); no polarity or selected
index must itself be hidden conditionally. Cap basis
rejection at n^2 attempts per choice, with negligible total
change. Compare with common failure dummy; only the two
honest endpoints pay for actually using the padded source
on failure. Repeat for polynomially many fresh calls with
both originals known. Use Q185's finite conventions and
check rather than assume same-length padding at n=1.
