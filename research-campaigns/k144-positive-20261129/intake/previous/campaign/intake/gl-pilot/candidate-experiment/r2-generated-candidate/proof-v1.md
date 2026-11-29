# A finite seed bank can be perfectly uniform once and insecure on reuse

Version1, 2026-11-14. Author proof; no external certification. Claim T0 from
plan-v1.md. Status: proved by the written argument, pending coordinator and
adversarial review. This is one explicit K mechanism and its unconditional
attack. It is not a general impossibility theorem for K or F.

## 1. Model, public library and admitted requests

Let V=F_2^d, d>=3, and identify covectors with row vectors. A symbol (u,c),
u,c nonzero and c(u)=0, denotes T_(u,c)=I+u c. Over F_2 this factorization is
unique: the image of T-I has a unique nonzero vector u, after which c is
determined. Matrices act on column vectors. A word (T1,...,Tm) evaluates to
T1...Tm, so the rightmost factor acts first. Each symbol is an involution.

Fix a public polynomially bounded integer t=t(d)>=1. The key pk=(d,a,b,t)
contains a nonzero a in V and a covector b with b(a)=1. Define

    L0(pk) = {T_(a,c) : c != 0, c(a)=0},
    L1(pk) = {T_(u,b) : u != 0, b(u)=0},
    L(pk)  = L0(pk) disjoint-union L1(pk).

The wings are disjoint: their putative common symbol (a,b) would violate
b(a)=0. Put r=d-1 and h=2^r-1. Each wing has h symbols; counting measure on
the 2h distinct symbol labels is the public step law. Membership and gate
evaluation have polynomial bit cost. The library is succinct: pk uses O(d)
bits beyond t's encoding, and does not explicitly list the 2^d-2 symbols.

Setup draws a uniformly random nonzero a, and then b uniformly among the
2^(d-1) covectors with b(a)=1. Thus its nonconstant public-library description
law is completely specified, before any secret word seeds are chosen. The
same pk marginal is used in the real and ideal games. We do not assert that
the induced distribution on distinct unordered libraries is uniform.

For a feasible length m let U_pk,m be counting-uniform on the ordered
L(pk)-symbol words of length m evaluating to I. This differs from the
common model's fixed full library S_d; it is explicitly the alternative K
public-library law. It does not establish a sampler for F.

The mechanism admits requests m in {0,2,3}. For m=0 return the empty word;
for m=2 choose a uniform L(pk) symbol and double it. Length1 is infeasible.
Lengths above3 are unsupported, not declared infeasible. At d=2, length3 is
infeasible and the two-symbol library has period2; the nontrivial obstruction
is stated only for d>=3. Every d>=3 has the length3 relations below, so odd
length must not be rejected merely because the historical S_N-transposition
model has a parity constraint. No MCMC kernel is used or implicit.

## 2. This library generates the full group

Choose a basis with a=e1 and b=e1*. Then L0 contains every elementary
transvection I+E_(1,j), j>1, and L1 contains I+E_(i,1), i>1. For distinct
i,j>1, direct multiplication gives

    (I+E_(i,1))(I+E_(1,j))(I+E_(i,1))(I+E_(1,j)) = I+E_(i,j).

Hence the generated group contains every elementary row-addition matrix.
Gaussian elimination over F_2 uses row additions and row swaps; a row swap
is the product of the three additions i<-i+j, j<-j+i, i<-i+j. No nontrivial
row scaling is needed over F_2. Thus these matrices generate GL_d(F_2).
Conjugating the chosen basis back proves the claim for every admissible pk.
The public library is nonabelian: e.g. I+E_(1,2) and I+E_(2,1) do not commute.
This is not an abelian-library planting control.

## 3. Complete classification of length-three words

Lemma1 (rank-one product). Let A=I+u c and B=I+v e be transvections over
F_2. Their product AB is a transvection if and only if A!=B and either u=v
or c=e.

Proof. Expand

    AB-I = u(c+c(v)e) + v e.

If u=v, then c(v)=0 and AB-I=u(c+e), which has rank1 exactly when c!=e.
Suppose u,v are independent. The rank of this expression is the rank of
the two-row coefficient matrix with rows c+c(v)e and e, because the map
from F_2^2 with columns u,v is injective. Since e is nonzero, the rank is1
exactly when c+c(v)e is 0 or e, equivalently c is 0 or e. Since c!=0, this
means c=e. In that case c(v)=e(v)=0 and AB-I=(u+v)c is nonzero rank1 with
c(u+v)=0. These cases exhaust the possibilities. QED.

For a word ABC=I of three involutions, AB=C. Lemma1 implies that the three
symbols are distinct and either share one image label u or one covector c.
For our library a cross-wing pair has unequal image labels, because b(a)=1
whereas every L1 image label lies in ker b; it also has unequal covectors,
because every L0 covector annihilates a whereas b(a)=1. Thus no cross-wing
pair has a transvection product. Every identity triple lies wholly in one
wing and has exactly one of the forms

    F0: ((a,c),(a,e),(a,c+e)),  c,e in a-perp, nonzero and distinct;
    F1: ((u,b),(v,b),(u+v,b)),  u,v in ker b, nonzero and distinct.

Conversely, all these triples multiply to I, because each wing is a set of
nonidentity elements of an elementary abelian subgroup. Both F0 and F1
contain exactly C=h(h-1) ordered words. There is no missing factor of6:
each ordered pair of distinct nonzero vectors specifies the first two
symbols and hence exactly one ordered word. Therefore

    |Omega_pk,3| = 2(2^(d-1)-1)(2^(d-1)-2),
    U_pk,3 = (1/2) U_F0 + (1/2) U_F1.

In particular, at d=3 there are12 words,6 in each family. At d=2 there are
none, since the hyperplane has only one nonzero vector.

Lemma2 (efficient invariant). For a word w of transvections define

    rho(w) = dim span{u_i : (u_i,c_i) is a symbol of w}.

For the classified triples rho=1 on F0 and rho=2 on F1. Gaussian elimination
computes rho in polynomial bit time. It is invariant under simultaneous
conjugation, because each u_i is transformed by the same invertible map.
It is invariant under Hurwitz moves: for the replacement (A,B)->(B,BAB),
the image labels (u,v) become (v,Bu)=(v,u+v e(u)), with the same span. The
inverse move also preserves that span. Thus the family split cannot be
removed by Hurwitz or simultaneous conjugation, however long they run.

## 4. Actual Setup and online Sample algorithms

The following exact procedures use expected polynomial fair-bit time.
No ideal word oracle occurs inside them.

DrawFamilyWord(pk,j):

1. If j=0, choose c uniformly from a-perp minus{0}; choose e uniformly from
   a-perp minus{0,c}; return ((a,c),(a,e),(a,c+e)).
2. If j=1, choose u uniformly from ker b minus{0}; choose v uniformly from
   ker b minus{0,u}; return ((u,b),(v,b),(u+v,b)).

By the ordered-pair bijection these outputs are exactly U_Fj. Rejection
from d fair bits is an explicit implementation. For d>=3, selecting the
second vector after fixing the first has unconditional acceptance at least
(2^(d-1)-2)/2^d >=1/4 per d-bit trial. Choosing the first vector has acceptance
at least3/8. Expected trial counts are bounded constants. The nested
implementation in check_candidate_v1.py has the same exact law.

Setup(1^d):

1. Draw public a,b as in Section1 and publish pk=(d,a,b,t).
2. For j=1,...,t independently draw B_j uniformly in{0,1} and then
   W_j <- DrawFamilyWord(pk,B_j).
3. Retain sk=(W_1,...,W_t). The actual planted relations, rather than only
   their family bits, are part of the specified secret setup data.

Sample(pk,sk,m):

1. Handle m=0,1,2 and unsupported lengths exactly as in Section1.
2. For m=3 choose J uniformly in{1,...,t}, independently on each call.
3. Read B_J from rho(W_J): rank1 means0, rank2 means1.
4. Return a fresh DrawFamilyWord(pk,B_J).

Step4 is also the exact output law of applying a uniform random public-library
automorphism to W_J. Indeed the stabilizer

    H_pk = {P in GL_d : Pa=a and bP=b}

is isomorphic to GL_(d-1), acting on ker b. It preserves both wings, and
acts transitively on the ordered independent pairs defining each Fj. A
uniform element of a finite transitive action sends any point uniformly
over its orbit, since all point stabilizers have equal cardinality. Thus
the specified exact refresh gives even a finite seed route with ideal
within-family conjugation scrambling the benefit of a perfect implementation.
Ordinary Hurwitz moves inside a wing only permute the commuting factors.

The executable implementation samples the same refresh law directly, so it
does not need to enumerate H_pk. Each setup/output computation is polynomial
in d and t (and output length), and uses O(td) secret bits for the bank.
In this fixed-length regime m<=3, all costs are poly(d,m,t)=poly(d) for
polynomial t, hence sublinear in N=2^d. This runtime statement is not security.

## 5. Exact same-pk games and the repeated-sample theorem

Real_q: run Setup once, then return (pk, Y_1,...,Y_q), with independent calls
Y_i=Sample(pk,sk,3) sharing the same sk.

Ideal_q: run the identical Setup, discard sk, then return
(pk, Z_1,...,Z_q), where conditional on pk the Z_i are independent U_pk,3.

The adversary is a classical uniform probabilistic polynomial-time algorithm;
our distinguisher is deterministic and uses only two outputs. No auxiliary
advice, secret-key access, or unavailable ideal-sampling primitive is needed.

Theorem T0. For every d>=3 and integer t>=1, Real_1=Ideal_1 exactly.
For q=2, total variation distance is exactly1/(2t), attained by the
polynomial-time test D(y1,y2)=1 if and only if rho(y1)=rho(y2).

Proof. Condition throughout on any fixed admissible pk. Let K be the number
of B_j equal to0 and P=K/t. Under Setup, K is Binomial(t,1/2), so

    E[P]=1/2,   Var(P)=1/(4t).

Conditional on the complete secret bank, each online output has law
P U_F0+(1-P)U_F1, and fresh call randomness makes the outputs conditionally
independent. Since the refresh erases every seed feature except its family,
this statement holds pointwise for the secret bank. Averaging gives U_pk,3
for one output, proving the first assertion.

For two outputs, conditional on that same bank, D accepts with probability
P^2+(1-P)^2. Hence in the real game

    Pr[D=1] = E[P^2+(1-P)^2] = 1/2 + 2 Var(P)
            = 1/2 + 1/(2t).

In the ideal game the two family bits are independent fair bits, so the
probability is1/2. This gives the claimed advantage. For the exact TV value,
the probabilities of each equal-family ordered bit pair00 and11 are
1/4+1/(4t), and those of01 and10 are1/4-1/(4t). Within any such family pair
both games have the same product-uniform conditional law. Summing absolute
differences over the four disjoint family pairs gives TV1/(2t). Averaging
over pk changes none of these formulas, which hold for every key. QED.

For every polynomial upper bound t(d)<=p(d), the advantage is at least
1/(2p(d)), which is nonnegligible in d. The security notion requiring all
polynomially many repeated calls already fails with q=2. No asymptotic
mixing claim or computational hardness premise is involved.

For any q and any concrete word transcript with k members of F0, the exact
real/ideal likelihood ratio is

    2^q E[P^k (1-P)^(q-k)].

This is a conditional mixture calculation, not a multiplication of marginal
probabilities. The proof conditions on the entire secret bank before using
independence, then averages once. At t=1 the exact q-output TV is
1-2^(1-q), since the real game has one common family and the ideal game has
that event with probability2^(1-q). This is the simplest explicit failure
of interpreting a hidden per-key choice as fresh per-output randomness.

## 6. Strict bounded-time formulation

Exact uniform sampling of C=h(h-1) choices is generally impossible with a
fixed bounded number of fair bits; d=3 already gives C=6. The exact theorem
above is therefore about an expected polynomial-time sampler.

A strict polynomial-time version preserves all output correctness and the
same exact two-family attack. Sample public a by at most L nonzero-vector
trials, using a=e1 on exhaustion; choose b from its affine hyperplane by
solving one pivot bit, which has fixed cost. This defines a possibly changed
but explicit pk marginal, identical in both games; the theorem's attack
holds conditional on every pk and needs no uniform pk law.

For every vector-selection operation in DrawFamilyWord, take at most L
independent d-bit trials and on exhaustion select deterministic valid
vectors by finding a basis of the relevant hyperplane. There are at least
two independent vectors for d>=3, so fallback always preserves the selected
family, length and identity. Each operation fails with probability at most
(3/4)^L, even conditional on the first selected vector. Choose L=d^2.
Coupling to uncapped trials bounds one output's deviation from its ideal
family refresh by at most2(3/4)^(d^2). This is negligible in d. The setup's
family bits remain exactly iid fair, and every stored/fresh word retains
its selected family; the actual seed vectors never affect later family
selection. Thus the rank-equality test still has acceptance difference
exactly1/(2t), provided J is chosen exactly uniformly.

For general t, exact uniform J may itself require unbounded fair bits. Either
take t to be a power of2 (already a counterexample for every polynomial
power-of2 bank schedule), or cap integer rejection at L trials and use
index1 on exhaustion. If p_j denotes the resulting fixed index law, then
the two-family test has exact advantage (1/2)sum_j p_j^2 >=1/(2t), by
Cauchy-Schwarz. One-output family balance is still exact. If integer
rejection uses ceil(log2 t) bits, per-trial acceptance is at least1/2 and
the capped index law differs from uniform by at most2^(-L). Neither variant
can obtain computational security by the runtime truncation.

## 7. Named obligation, exceptions and proof dependencies

Necessary obligation K-INVARIANT-CALIBRATION: for any efficiently recognizable
class invariant retained by a proposed per-key refresh, its per-key class
mass must have negligible setup-induced variance around the target class mass
(under exact within-class refresh and correct one-output class mean).

More precisely, if a fixed pk target has a class bit with ideal mass alpha,
and a secret key induces class mass P with E[P]=alpha, conditionally iid
outputs give an excess2 Var(P) in the same-class equality test. This follows
from the preceding two-line expectation calculation, with1/2 replaced by
alpha. It is a necessary condition for that mechanism, not a sufficient
condition for full word indistinguishability. In the candidate,
Var(P)=1/(4t), so this named proof obligation is refuted for polynomial iid
seed banks. No plausible hardness assumption can override the exhibited
efficient distinguisher.

Explicit exception: if t is even and Setup deliberately stores exactly t/2
seeds from each family, then P=1/2 deterministically. The exact refresh
mechanism then gives q independent U_pk,3 words for every q. A fresh fair
family choice on each call does the same. Hence the obstruction does not
rule out reusable setup, carefully balanced seed banks, or generated-library
samplers in general. It also does not extend automatically to longer words:
their class structure and conditional counts require new proofs.

Dependencies: elementary F_2 linear algebra; rank-one product lemma;
Gaussian-elimination generation; exact binomial finite-support law; literal
Setup/Sample randomness specified above. All are proved here. No literature
theorem, LPN trapdoor, iid-to-isotropic transfer, unique-word claim, exact
approximate-flooding claim, or library-changing fixed-law move is used.
The group stabilizer explicitly preserves THIS generated public library.

Boundary/falsification checklist: d=2 gives no triples; m0/1/2 have the stated
laws; d>=3 admits odd length3; t1 yields TV1/2 for two samples; balanced banks
give TV0; different pk values do not alter the same-pk formulas. The CP-1
cached-prefix regression is retained: marginal bounds cannot be multiplied.
Here independence is used only conditional on the full shared secret bank,
and its posterior variance is exactly the source of the attack.

The first unavailable step toward a secure nontrivial longer-word construction
is an explicit mechanism that changes or exactly calibrates all exposed
per-key invariant weights while sampling the correct conditional literal-word
law. It remains unresolved; this report claims only the precise obstruction.
