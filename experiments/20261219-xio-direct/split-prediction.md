# Q195. Three weak tasks with two different length budgets

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q186](uniform-word.md), [Q193](shared-read.md),
[Q194](prefix-routes.md). **Author transfer; the three
producers are not known in general.** This uses Q194's
proof for the actual prefix words constructed below, not
an implied general closure of affine readers.

## 1. Sufficient task for arbitrary short sources

Fix rational 0<beta<=1/128 and 4 beta<=gamma<=1/4. Use
alpha=beta/4 and Q186's r=floor(beta n), d=floor(r/2^28),
p=2^-d, H=2^(3r). Let k=floor(gamma n). For any original
polynomial-size word of positive n-wire NOT/CNOT/Toffoli
gates with distinct wires and rightmost acting first,
let P be its permutation, N=2^n. Use any common output
linear basis (L,Z) with lengths k,n-k. For each of

    R_0 = L P,    R_1 = Z P,    R_2 = P^(-1)

separately, use Q186's question. That is, choose uniform
invertible affine A, form a row on the 2^r points A(u,t)
of the bits of R_i, and choose a uniform binary mask M
of *that row length only*. Request prediction of the sign
of the last bit after flipping it by the parity of that
masked row. The real input word to each question still
has length <=H by Q186 Section 2: an output linear form
after P adds only poly(n) gates, and no query needs an
inverse of a rectangular map.

Require the expected **absolute** signed correlation of
the designated response bit on uniform inputs to be >=2p
in each question type for each original. Average over A,
M and private coins; blank counts zero. Responses are
ordinary n-wire words with no restrictions on other bits.
Allow different maximum lengths:

    i=0:    L_minus = 2^(floor((n-k)/2)-4r),
    i=1,2:  L_plus  = 2^(floor((n+k)/2)-2r).                      (195.1)

Both budgets exceed H eventually. As in Q186, require
bounded poly(N) generation and negligible-in-N comparison
on equivalent queries including unequal lengths, given
both inputs against nonuniform poly(N) tests. Table-only
procedures suffice. A fixed choice of basis works, or it
can be selected deterministically from the common table.

**Conclusion if supplied:** comparison B for every fixed
polynomial source bound with the Q194 length
2^floor((1-beta/2^26)n), same n wires, exact on every
input and tape, bounded poly(N) generation, negligible
gap in N for the full words given both spellings including
unequal lengths and polynomially many fresh calls.
For example beta=1/128, gamma=1/8 allow exponents
0.40625 for the first eighth and 0.546875 for each of
the other tasks, up to rounding. These are simultaneous
requirements. This is not a uniform relaxation of the
old Q186 budget.

## 2. Lists and selector

Apply Q186 Sections 2-4 independently to the three row
types. None of their pointwise utility proof uses that R_i
is injective: the point-flat incidence calculation is on
the *input* and the union bound uses at most n output bits.
For a row with k or n-k output bits, (186.1) and the
shift by a unit mask are simply on the shorter row. In
particular the mask sum for a guessed sign has no cross term
between L and Z.

With negligible failure each gives a list of maps of
log size <=3d+O(log n), hitting its true entire block
at each point except within N 2^(-r)/p^2 inputs. Use the
first list as C, the product of the first and second lists
combined through the inverse linear basis as F, and the
third as G. This is a product of **choices of indices**,
not a sequence of function compositions. Its largest log
count is <=6d+O(log n)<alpha n/2^18 eventually. As P is
bijective, pull the inverse exception set back to x;
the sum of the three exceptional counts is below Q194's
N^(1-alpha/50). Only here is the original bijectivity
used in this union bound.

Apply Q186 Section 5 separately to the two forward blocks
and combine their results through the inverse linear basis
for V. The expensive sign table per mask is still on n-r
bits, **not** on the output space of either projection.
The bit price is at most

    2^(400d+o(n)) ( 2^r (L_plus+1) + 2^(n-r) )
       <= N^(1-alpha).

Failure and exception counts fit as above. These bits are
only used for final selection on original addresses.

## 3. Price after the prefix changes the input

For an affine substitution the Q186 list readers cost
at most 2^(r+400d+o(n)) (L_i+1) for i=0,1,2. In particular
the C reader has price

    <= 2^((n-k)/2-3r+400d+o(n)).

This meets Q194's first price. Each prefix U in Q194
therefore costs at most

    2^((n+k)/2-3r+400d+o(n)) < L_plus.

The actual forward addresses use U^(-1) and A_source^(-1)
after Q194's affine injection into n bits. These two words,
denoted jointly by W, still fit L_plus. There is no need
to make this assertion about arbitrary words as long as
the coarser cap of Q194 Section 1.

To obtain a bit of F following this W, expand the Q186
majorities as originally. For each slot choice, the inputs
of the response word are the coordinates after W and an
invertible affine transformation (inverse question chart
and the slot shift). Append these maps to W, **then** the
response. Use Q134 on the entire composed word and the
original injection. The questions' slot comparisons and
the input last-bit sign also use bits after W and affine
maps, hence the same probe rule. Blank answers and fixed
polarity use constants. This construction does not call
an arbitrary affine-only reader on W. It explicitly pays
for every repeated W, even when picking different answers
inside a single slot selection.

Per requested bit, including both lists and linear
recombination, the bound is

    2^(r+400d+o(n)) (L_plus+|W|+1)
       <= 2^((n+k)/2-r+400d+o(n))
       <= N^((1+gamma)/2-2 alpha).

The same holds for G even without W. Thus (194.1) and
the entire collision proof apply. The compared joint
supplies are obtained by fresh response calls at publicly
determined masks. For equivalent original descriptions all
corresponding queries are equivalent. Use Q186 Section 6's
hybrid, fixing the basis, public randomness, two originals
and call index as advice and generating the other calls
honestly. All reader construction, including composing W,
is common postprocessing. Use the exact fallback and
padding provisions of Q194.

## 4. Present target

For each of (195.1) one can alternatively seek a table-only
common permutation of at most half that budget and a
classical reader of Q193's price. In particular it suffices
to capture mean squared Walsh mass >=16p on lists of size

    floor(L_i/2^r)

after that permutation, since polynomial overhead on this
list fits the other half. This is a target on **different
question distributions**; merely reusing an expensive
full-row answer in the low-budget label task would not
qualify. The unsolved problem is to obtain a short
comparable choice of coordinates and a useful read on
every required source, or otherwise supply the three
predictions. No consequence about unconditioned mixing,
cryptographic hardness or an existing assumption is used.
