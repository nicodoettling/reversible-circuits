# Binary line route: bounded proof review, 2026-12-19

**Verdict: keep the restricted theorem and conditional reduction.** No
algebraic or exponent correction needed. Qualify the headline at lines
7-10 by *fixed common H and public layout*, as in line 123, and read
the optional repair cost at lines 253-255 into nu as detailed below.
The general short private cover in lines 240-270 remains unresolved.

References below: B = [binary-route/report.md](../binary-route/report.md),
Q9 = [common-affine.md](../common-affine.md), December [plan](../plan.md).
Review of working-tree texts, SHA-256 at intake:

    b9e8e8445b47809fc51df6a8d31792949fb966a490c7e0640a2cf7b925207dc8  B
    1b01d9b94f23674ed2c5f6e79bfd2ff6be4146065bc3b054872b559eb0a51880  Q9

The target is Q9:20-49,213-260, especially the single programmed change
in Step 2, not equality of distributions for different H. Use Q9's
original m=floor(b/(512(d+1))), k=2^(8m), fixed d, not Q10's dimensions.
All statements here concern the scalar publication on a+c address bits,
N=2^n, n/4<=h<=n. This is a proof review, not external certification.

## Exact law and error

**Proved internally (B:39-147).** Let D=64, R=127. In a square each
slope partitions the Q^2 rows into Q lines of size Q. Distinct slopes
through i share just i, since subtracting their equations determines x
and hence y. Thus each of the R parity checks at i uses a disjoint
set of Q-1 *other* rows. For fixed i,j, all P inputs to majority are
the Z inputs XORed with the same E_ij. An odd majority complements
under simultaneous complementation, giving T_ij=B_ij+F_ij over F2.
The degree-D representation follows from the coefficient of X^D in
(1+X)^w for 0<=w<=2D-1: for w>=D remove the factor 1+X^D, leaving
degree <D. Thus the feature expansion includes every required monomial
after multilinear reduction, including the affine term and constants.

Each F_ij=1 consumes at least D distinct marked neighbors in column j.
Hence F is zero at square loads <=63 and D |supp F_i| <= R(Q-1)s by
counting neighbor-column incidences. The load bound is sufficient, not
necessary. At load D, one other point on each of D distinct incident
lines already gives F_ij=1 at an unmarked i. Removing one of these
points sets it to zero. This last calculation checks the threshold,
not by itself a claim of equal readings for two representations.

Fix common H, equal B, and fixed erasures K. The line table C and
each row's feature map restricted to retained columns are then fixed.
At rank r_i of that map, every attainable image has exactly 2^(L-r_i)
coefficient vectors. Translating independent fair basis bits of its
kernel by the supplied expansion gives exactly uniform mass on that
fiber, including at rank zero or full row rank. Consequently:

* Without erasures, equal F gives the same row images B_i+F_i and
  identical sorted residual lists. In particular both inputs obeying
  the load bound suffice, even for multiple changed rows.
* If K covers both residuals, retained images equal the restricted B_i,
  and stored override bits are the same. All-erased columns are allowed
  algebraically; the length guarantee still needs the stated cap.

The joint law is the product of those row fibers **given** the common
tables and K, with fresh basis coins independent of any cover coins.
The instruction compiler must use only these published data, fixed
conventions and padding. No expanded coefficient preimage or chosen
tuple identifier is released. The equality survives both operands as
fixed context, deterministic compilation and independent repetitions.

**Proved internally (B:137-168; Q9:145-173,190,219-232).** Changing w
does not affect its own excluded-row parities. For i different from w,
at most one input changes, by delta_j. The integer weight of the other
126 inputs must be exactly 63 to make that change matter. This proves
(4), including zero delta and nonincident pairs. For (5) fix the Q9
seed matrix and prescribed spellings, not the programmed V, cap success
or line tables. Each ordinary raw flag requires one of <=d light errors,
hence has probability <=d k^(-1/2). Each other line parity is one with
probability <=rho by a union bound. The disjoint row tapes make the
other-line events independent under this conditioning; they exclude
both i and w. They are also independent of delta_j, an XOR of w's raw
flag and the independent pad-noise bit, of probability <=(d+1)k^(-1/2).
Union over subsets of 63 lines and R(Q-1)M neighbor-column pairs gives
(5). No column independence or conditioning on the complete H is used.
With t=floor(m/2), the unclipped expression has log2 equal to
c - 3.5 D m + O_d(1), so the bound clips to one eventually. It does
not supply negligible loss for unrestricted Q9.

## Literal price

**Proved internally (B:181-238,272-284).** Rightmost first, the stated
commutator is (03241). With p=(01)(23), a=(02134), one has
a^(-1)p=(02143) and p (02)(14)=(03214). Thus the first two renamed
copies multiply to p on one; concatenation gives parity in that
involution; two copies of the concatenation, one relabeled, convert
back to a cycle. Zero always gives identity on all five states. Any
state relabeling preserves even choices. This pays a constant per XOR
input, not a powered length in the number of terms.

A fixed-slope lookup has (a-2t)+t+c address bits. Its binary linear
index and balanced address equality cost poly(n) per address. In (6)
there are <=2^R slope subsets, constant in n. Factor out their C
products **before** expanding the J parities. Thus all line lookups
cost poly_D(n) IM/Q, not this times L. The L coefficient and H monomial
lookups cost poly_D(n)(I+M)L. Each fixed slot needs poly(n) row lookups
and a balanced comparison with the column. Parity combines disjoint
live matches, followed by a constant-size override or XOR. This yields
(7) including labels and padding. Dense Phi is derived, not printed.
Elimination, enumeration and verification are bounded poly(N) for
fixed d,D. Before Q>=R and 2t<=a, use the common finite table branch.

Relative to IM the rank arm saves at least b/(d+1)-o(n) bits in log2
length, since L=O_d(2^(512dm)) from the actual Q9:205-209 height.
The looser height alone would not justify this D=64 calculation.

* Residual mode: t=floor(m/2), T=O(M 2^(-m/2)) by (3). The slower
  savings are m/2-O(log n), exceeding (a+c)/(8192(d+1)) eventually.
* Cover mode: t=floor(m/512), A=2^(2t). The union needs at most
  A^64 ceil(M 2^(-m/2)) <= 2 M 2^(-m/4) slots. The line term saves
  t-O(log n), exceeding (a+c)/(2^21(d+1)) eventually. The number of
  local calls is (I/A) binom(A,64), polynomial in N.

## Cover implication

**Conditional (B:240-325).** The missing algorithm must meet (8) on
capped supplied inputs and prove the averaged joint comparison at the
full surrounding nonuniform size. Its issuer sees just one local tuple
and H. No claim follows here about the existence of such an algorithm.

Every column with >=64 marks belongs to some called intersection, so
the honest union covers every residual. For a changed row w exactly
J=binom(A-1,63) subsets contain it. Fix an order independent of the
draws. In each comparison the enlarged context supplies both full
tuples; regenerate all other calls in their designated modes with
fresh coins. Overlap of their inputs is harmless. Average over the
specified Q9 law, **not** a pointwise bound obtained by conditioning
on operands. The ordered array therefore costs at most J nu.

A single randomized postprocessing works for the entire telescope:
deduplicate unions, select the first tuple with zero residual outside
them, use fresh kernel coins, and output a common dummy if none passes.
On an endpoint its generating tuple passes; if the other passes too,
the fixed-cover law above applies conditional on the tuples and cover
array. This establishes the endpoint marginals without requiring the
same union to cover both representations or any mixed array to work.
The tuple choice is confined to the proof.

**Accounting clarification.** If (8) needs verification and exact
intersection fallback, take nu for the repaired algorithm. For raw
gap nu_raw and endpoint failure probabilities f0,f1 on common-good
pairs (unconditional masses), nu <= nu_raw+f0+f1 by coupling. Repair
fits since s<=T0 eventually. Do not silently set nu=nu_raw. With exact
or repaired covers eta=0 on capped inputs, beta<=J nu, contributing
2 q0 I J nu in (9.4). The common over-cap dummy is proof-only: an
unchanged overflowing row gives equal dummies, and selected overflows
cost at most eta0+eta1 as in Q9. Each real endpoint checks only its
own caps; no old flag persists into Step 3. Keep Q9's fresh calls,
whole-domain verification and direct fallback.

**Dependencies.** The line identities, restricted equality and price
are unconditional. Only the probability estimate uses Q9's raw flag
law. The cover implication is a construction target, not a new
premise. Further use of Q9 retains its independent black-box comparisons
at Q9:72-97 and its other proof obligations. No full NCT result, external
primitive assessment or cryptographic testing is included.
