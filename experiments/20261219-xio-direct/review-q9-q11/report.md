# Internal review of Q9-Q11, 2026-12-19

**Verdict: keep the conditional scalar reductions, with qualifications below.**
I get the signs, midpoint laws and length saving claimed for the composed
parameter choice. This does not construct S, establish its comparison,
verify any external premise, or prove the outer NCT composition. The first
unresolved step here is still positive-slot.md:23-54,214-219: actually
give a short, fixed-layout, one-input algorithm with (11.1) correctness
and prove (11.2) for the stated joint output. The issuer does not get
the relation witness. This is a missing construction, not an assumption.

## Scope and readings

T0 is frozen in [halfway.md](halfway.md). Parent files and line numbers
are relative to this role's parent directory. December plan.md:10-25
governs, not November's uniform-bridge task. This is a nonblind
proof-only review of the uncommitted texts at HEAD
55749c98b892df5026e5db3920b08ad8f8d033fa. SHA-256 at intake:

    c499e4d30e8ac618458c6fb9b0cb80bed3b10f34f13bae2e5729d7fdcc6cf54a  common-affine.md   Q9
    afedaaf62b9aa0481eb9b3bb89644ff31c947fdd1b6e5feead0eed3dd5522343  point-slot.md      Q10
    fe51f5d1240f7150cc534cb04d5f2f41a4a1ef92ca3c96a1f4af3fa785f483d2  positive-slot.md   Q11

For each uniform public depth bound o(n) use poly(N)-accessible binary
circuits on n/4 <= h <= n bits with identical truth tables, N=2^n.
The reviewed output is a program in A5, rightmost acts first, entire
product identity or one fixed 5-cycle, on every address and all five
states. Compare q0=poly(N) fresh complete outputs with both inputs and
all released data, uniformly over pairs, for nonuniform poly(N) tests.
No external setup or cross-call state. Only the independent comparisons
as specified in Q9:72-96 and Q10:72-92 enter as black boxes, with sizes
including the whole simulation. No external primitive, experiment or
prior campaign is being certified. The finite calculations below are
deductions, not security tests.

**Text corrections for composition:**

* Q10:42-44 must read **some fixed** 0 < gamma < 1 (as at Q10:241-242
  and Q11:31-32), not a universal saving. Q11 supplies a transformation
  with slot error J2, not the literal J0 of Q10:38-40, and shared
  preprocessing, not independent full setups per slot. Use Q11:12-21
  and the contextual comparison below throughout. The parameters at
  Q10:17,303-305 replace Q9:159 and Q10:24, including in the premises.
* Q9:89-90 and Q11:187: with h varying, the needed statement is
  N^Omega(1) to N^O(1) for the growing generator lengths and dimensions,
  not a single power up to constant factors. Use Q9's M samples, not
  the particular sample-count example in sparse-transfer.md:35-36.
* Q10:170-179: keep the translated F' until **after** the column changes
  if holding Y fixed. Refresh F' and recompute Y before undoing the
  programming. Q11:35-37: the check is a publicly specified procedure
  **given the private input**, not verification from published data alone.
  Neither that check nor a success flag is a release in the hybrids.

## Q9: formula and common matrix

**Proved internally, Q9:62-70,98-153.** Unfold the universal Boolean
circuit to a formula *after* adding selectors. Make every occurrence,
including repeated inputs, a fresh wire. Its gate tables are public;
private truth bits are data leaves. At distance t, p_0=0 and
p_(t+1)=2(1+p_t), so the child halves have exactly the length of the
parent label. At the two active indices the pads cancel bitwise on
every tape. Parallel coordinate selection from four records costs
constant fan-in-two depth per level.

Fix the true wire values. With independent coins, the masked bits and
active payloads are independent uniform, and the disclosed root mask is
determined by the output and masked root bit. Conditional on these data,
eliminate inactive records bottom-up. Each has an inactive child half
unique to that parent record as a pad. Its possible uses as a payload in
lower inactive records have already disappeared under marginalization;
it is not in an active record or a published leaf label. Thus it can be
integrated out to an independent uniform record, even when both inputs
are inactive. This yields exactly the simulator given the output. A
single leaf publishes its masked bit and root mask; repeated inputs and
constant gates need no extra independence of the true bits. This is a
uniform-coin proof only.

A fixed record coordinate uses at most three masks, two possible payload
bits and two pad bits. A published leaf uses at most its input, mask and
two candidates. Take the full public dependency union, not the selected
path. With w=2^floor(b/2), fixed stretch composition exponent >5 suffices
for M=2^(b+o(n)) coins; truncate only after composing. The resulting
degree bound d=7 max(1,t0) counts private leaves too. Substitution of
light linear seeds cannot raise degree after Boolean multilinearization.
With C=2^20(d+1), m=floor(b/C), B=2^m, k=B^8, there are < d B^2 heavy
coordinates. Including the subexponential private bits, the variable
count is eventually <=3k. Ordering padded squarefree monomials once,
with row bits **variables**, gives a common H0 and

    r <= (3k+1)^d+k+1 <= 2^(8dm+O_d(1)) <= 2^(b/32768).

**Proved internally, Q9:161-210.** For light weights a_v <= M/B^2,
their sum is <= dM. At noise rate B^-4, the log exponential moment of
the weighted sum divided by M/B^2 is <= (exp(1)-1)d/B^2 by independence
of the input errors. The threshold M/B in these units is B, giving
(9.3). Unit weights for the new list give eta1 at Q9:227. No column
independence is used. Compute full lists before the cap; an unrelated
oversized row triggers the same dummy on both sides.

**Conditional, Q9:214-259.** Keep both source descriptions and all other
row spellings fixed. Distinguish the Q9 seed matrix from Q10's bucket A.

1. Supply W and shift its challenge vector by the already computable
   G_i(x_i). Uniform stays uniform; the programmed law uses no witness
   in this simulation. The honest P call can be generated in full.
2. Now draw the programmed law internally. The sum of the two linear
   readings is G_i(x_i^0)+W theta+V = 1_L + Z. Apply just the averaged
   Q10 comparison below. Pay eta0+eta1 for the selected lists; do not
   condition a primitive comparison on their fitting.
3. On the alternate side the old seed decomposition, ordinary list,
   its cap flag and its load checks must be gone. The light-seed
   challenge supplies the common seed matrix and its selected light
   string (at most M samples). Redraw heavy bits, other ordinary rows
   given that matrix, W, theta and Z; compute H0, G_i and programmed V.
   The alternate slot inputs need no old secret or error.
4. With uniform seed, telescope the full generator compositions, keeping
   later stages as deterministic processing. At independent uniform
   coins the entire selected encoding has the same law for both
   spellings, independently across columns given their common true
   bits. All selected-spelling dependence now factors through that
   encoding, including V, Hmat and the downstream publication. Reverse
   on the other side. There is no claim of equality given the old
   secret list, generator coins or a selected-spelling tag.

## Q10: one row through one bucket

**Proved internally, Q10:72-148.** Write P=n^2 for slot count, L0=(I/B)MP,
ell=n^4, q=2^ell, Delta=q/2 and D=2^floor(m/1024) for bucket dimension.
All ring sums use R=Z/qZ. For box width W0 the stated comparison cost is

    eps(W0) = eps_A + 10 B exp(-pi n^4) + B D n^2/W0.

Indeed the two integer tails beyond D n^2 are bounded by twice the
integral starting there, <= D exp(-pi n^4)/(pi n^2); the stated central
normalizer suffices. Add an independent box to either challenge. A
coordinate shift of magnitude <= D n^2 costs <= D n^2/W0 in variation,
also after reduction modulo q. Sum over coordinates. This is just the
error-law accounting for the given comparison, no premise transfer.

For a fixed column, conditional on the Q9 seed matrix, a flag requires
one of at most d light perturbations. Independent row tapes give the
union bound over (P-1)-subsets in (10.4), including mixed spellings.
This bound is averaged **before** fixing the full programmed operands;
it is not needed conditionally on V. Outside this event every ordinary
load is <=P-2, the one-row alternate has load <=P-1, and an intermediate
toggle fits even at P. Charge eta_load once in a row change, not per
column. No bound from list length alone is used.

Summing the shares gives T Hmat[:,j]. Subtraction cancels the ZT term
and changes -Delta E_j to +Delta E_j modulo q. The binary lift therefore
recovers the intended parity whenever circular error is < q/4. The
Q11 allowance gives r J0 + P J2 < q/4 eventually; the two high bits'
XOR implements nearest-center decoding off the ties. No need to round
separate terms.

**Conditional, Q10:150-214.** Fix valid Q9 operands and the affected
row t before bucket randomness. In that bucket program z by adding
Delta e_t to the box challenge at cost eps(H). Generate the entire
context from A,z, including Q11 preprocessing, without theta,e. Only
in the following comparison draw theta,e internally. With v=(-theta,1)
and integer row difference delta,

    Delta e_t delta - (Z v) delta + e delta = 0,
    T' = T - v delta,   F' = F + e delta,
    a'_j - a_j = -c_j v,   c_j = delta Hmat[:,j] in the integers.

Thus the old Y works for both representations with the translated F'.
Keep Y and preprocessing fixed across the intermediate calls. Use
|c_j| steps with aggregate increment lambda v, lambda=-sign(c_j);
zero needs none. Their parity is the required mark change, including
negative c_j and even nonzero c_j (two consecutive toggles restore
the mark but change the aggregate). Each new placement is uniform
because restricting a uniform injection has equally many extensions,
and each share translation is a bijection of sum fibers. This preserves
the product of column laws conditional on the aggregate data; the proof
does not require the successive steps to be independent.

For a step from aggregate g to g+lambda v the exact empty-side recipe is:

| Step | Empty aggregate | Sign in (10.3) | Use |
| --- | --- | --- | --- |
| insert | g | lambda | forward |
| delete | g+lambda v | -lambda | reverse |

Place the other marks uniformly, reserve a uniformly unused index and
put the supplied uniform empty share there. In a fiber with P>=2 each
such share has the same number |R|^((D+1)(P-2)) of completions. Pick
P-2 other shares uniformly and solve for the last from the empty
aggregate; when P=2 just solve. These other shares are identical for
both endpoints. The choice of slot and direction does not depend on
the selected share. Generate earlier/later columns at the required
aggregates and all other buckets. In Q11 regenerate the other slots
**using the same preprocessing**, not separate copies of that setup.
This gives at most M r contextual calls with no placement factor.

After the final step T' is uniform conditional on the witnesses and
independent of the translated box conditional on them. Replace F' by
an independent J0-box, recomputing Y, at cost <= B r H/J0: each of the
B r coordinates shifts by at most H because |delta_k|<=1. No division
by the probability of a given Y is valid or needed. Now undo z
programming at cost eps(H), again generating from A,z alone.

## Q11: layers, signs and shared data

**Proved internally, Q11:56-106.** Use L=n^2, H=2^L and
(J0,J1,J2)=(2^(3L),2^(5L),2^(6L)). In (11.4) the explicit residual
cancels the u_j, the active rho_j and the active s_j z contributions
when added to the programs. At high layers the two Delta e_t0 terms
sum to zero. At layer zero there is exactly the desired mark or none.
The error bound (L+1)(J0/2+J1)<J2 holds eventually for either mode.

For correctness only, A,w_0 is a uniform pair by translation of fresh
uniform z. For j>0 compare the local failure indicator by adding
s_j z + Delta e_t0 to a width-J0 challenge with independent z. Supply
fresh u_j and independent mode/position, and check all consistent rows
and all five states using these inputs. The indicator requires only
A,w_j,u_j, mode/position and S coins, not rho_j, eta_j or the residual.
Its expectation differs from the uniform case by <= eps(J0). This
argument would not simulate the joint public release and is not used
for that purpose. Reuse across L0 slots is covered by a union bound,
not conditioning on earlier slots succeeding. No correctness is needed
under a programmed comparison law.

**Conditional, Q11:108-189.** With high counter a, the displacement of
the encoded integer is 1+2(a'-a). Keeping a gives +1; decrementing a
gives -1 except at a=0, where it is 2^(L+1)-1. Both maps preserve
uniform high bits. Pay the exceptional 2^-L once for the coupled pair;
do not sample the marked law conditioned on no wrap. Already at L=1,
a=1 gives 1-2=-1, while a=0 wraps to displacement 3. This boundary is
an integer check only. Write h_j=a'_j-a_j and theta_j=s_j theta+rho_j.
Translating the layer keys by -h_j theta_j preserves their product
uniform law given bits and preprocessing, **before** exposing residuals.
Their changes in (11.4) give

    d0' - d0 = sigma - sum h_j s_j,
    x0' - x0 = -(sigma - sum h_j s_j) theta.

Both vanish off wrap, so the empty-side residual stays fixed even in
hybrids with only some layers changed. Since s_j is even for j>0, the
programmed position is t at zero and t0 above, also when t=t0.

For each changed layer, fix the independent bits, sign and position
before the challenge. Given the full (11.2) data, sample the original
theta,e independently, generate z, and set rho_j=theta*-s_j theta and
eta_j=e*-s_j e. Then w_j=w exactly. Conditional on the original witness,
rho_j is exactly uniform; comparing the two joint laws reduces to a
box translation of size <= B s_j H/J0 <= B 2^-L in variation. This is
a comparison before fixing w or rho_j,eta_j. Releasing them preserves
the bound by deterministic processing. Use signed translation with
sufficient width and totalize out-of-range encodings identically; do
not reject and resample.

For h_j=1 the original key is u, and for h_j=-1 it is u-theta*;
the latter step is the reverse challenge. Draw the uniform Q10 empty
share independently, fill the other shares by the preceding recipe,
and form the residual using **original** layer keys. Generate the
remaining layers on their indicated sides, all other slots and the
rest of the publication from the same bucket data with fresh local
coins. This reconstructs the joint view, including the witnesses
allowed in (10.3), without any challenged S tape. Two endpoint box
charges per changed layer and at most L+1 changes give (11.8).

## Five-state expansion and calls

**Proved internally for the stated layouts, Q9:261-301, Q10:216-256,
271-308, Q11:191-212.** In sparse-transfer.md:151-169 the indicated
rightmost-first commutator is (03241). Renaming states of every
instruction by any permutation preserves evenness. AND uses two copies
of each argument, NOT one inverse and a constant; thus depth t above
leaves of length <=K, K>=1, costs <=4^t K. Do not insert a general
group test at every AND. The finite conversions in weak-prediction.md
Sec. 4 cost constants where needed; e.g., for Q9's nonprivate price
check convert to an involution only at XOR inputs and back once.
A truth lookup of arity l=O(n) costs poly(n) 2^l by balanced address
tests concatenated on disjoint matches.

For s summands a carry-save layer leaves 2 floor(s/3)+(s mod 3),
so excess over two shrinks by a factor <=2/3. Two XORs for sum and
a majority for carry fit in 16 AND/NOT layers. Prefix generate/propagate
composition adds O(log ell) depth. Thus even including bit masks and
the ell shifted partial rows per product for D+1 products, the bounds
64 log2(r+2)+O(log n) and 64 log2(D+2)+O(log n) suffice on their
respective arms. The Y sum must be parallel to the slot sum; only
poly(n)-many operands, final subtraction and threshold sit above the
slot programs. This gives the following cost before Q9 decoding:

    poly(n) [ (I+M)(r+2)^128
               + (IM/B + I)(B^(1-gamma) + B^(1/8)) ].

Indeed (D+2)^128=O(B^(1/8)). At each fixed S instruction look up the
two permutation labels on (bucket,column) and the scheduled input on
the whole row separately. Constant-size Boolean controls for the
resulting element, followed by bounded products of controlled cycles,
cost a constant number of copies. Concatenate in instruction order.
This uses a common schedule, not arbitrary adaptively chosen row
variables. Residual coordinates use the same two lookup arities. Even
explicit storage of the matrices, residuals and shared fields fits:
up to poly(n), r(I+M), I(D+1) and (IM/B)(D+1). The lookups can embed
them in the program without any external setup.

Let kappa=min(gamma,7/8), a=floor(h/2), b=ceil(h/2), c=b+e with
e=o(n) the Q9 column padding exponent. Relative to IM=2^(a+c) the
first arm saves at least b-b/256-O(1) exponent bits before polynomial
factors. The second saves kappa m-O(1) since B<=M. Eventually
a+c<=3b and m>=b/(2C), so xi=kappa/(12C) works after polynomial
factors. Specializing the E=2^e offsets uses one publication, not E
independent calls. The decoder has o(n) depth, hence at most 2^o(n)
additional copies even with the offsets. Length <=2^((1-xi)h+o(n))
fits the public 2^floor((1-xi/2)h) padding, including the direct
2^o(n) fallback and polynomial label costs. This is a scalar bound.

**Conditional finite ledger.** Write eta_S,beta_S for Q11's target
errors, and eta0,eta1 and eta_load as in Q9 and Q10. Work with the
actual bounded P for Q9. Inside (10.6) switch to ideal injections at
both endpoints: with n^2+ceil(log2(P+1)) fresh bits per index, reducing
modulo the remaining count costs <=2^-n^2 conditionally on every
matching placement prefix. Sum over <=L0 indices, giving delta_p
below. In this inner comparison, after fixing Q9 operands, ideal
placement choices (including the reserved index) are independent of
the bucket challenges. Average over those polynomial-bit choices, or
hardwire them as nonuniform advice, rather than call an unbounded
exact sampler in a bounded test. No such fixing of a challenge-dependent
list is used in the outer Q9 comparisons. Conservative bounds are

    delta_p   = L0 2^(-n^2)
    eta_P     <= eta_load + L0 (L+1)(eta_S + eps(J0)) + delta_p
    beta_slot <= 2^(-L) + (L+1)(beta_S + 2 B 2^(-L))
    beta_P    <= 2 eps(H) + B r H/J0 + M r beta_slot + eta_load + 2 delta_p
    gap       <= q0 [ 2(eta_P + I eta0)
                    + 2 I (2 eps_L + eps_G + beta_P + eta0 + eta1) ].

Here eta_P excludes Q9's separately charged ordinary list overflows;
eps_G sums the individual composition gaps. All multipliers are poly(N)
and also polynomial in each relevant growing dimension. For each
nonuniform test include full generation and processing of the other
calls and both source descriptions in its size. Use a fresh telescope
across calls, not independence of correctness events under shared data.

Bound every branch and replace malformed syntax by a fixed legal dummy
as needed. Verify the decoded product on all 2^h addresses and five
starting states in poly(N) work. Substitute the direct circuit on
failure and pad. In the proof remove fallback on the two honest
endpoints at the stated failure cost **before** comparing unchecked
publications. Do not carry private verification decisions into the
hybrids. For the finite prefix where inequalities, m>=4, P>=2 or
bucket dimensions fail, a canonical lexicographic scalar truth table
with one padded block per address works, including constants. It
claims no asymptotic saving on that prefix.

**Disposition.** Internal algebra and size bounds: keep. Contextual
comparisons: conditional as quantified above. No new assumption,
no general sampler verdict and no certification of the downstream
conversion to same-wire NCT words.
