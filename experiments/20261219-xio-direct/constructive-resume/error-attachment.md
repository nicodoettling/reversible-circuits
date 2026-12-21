# Aggregate roots and a change of error attachment

Role 2, continuation at 146675c. [Contract](../plan.md),
[PP](plaintext-publisher.md), [pivot construction Q136](../pivot-columns.md).
Author calculations, not independently audited. **Unrestricted B open.**
Two actual issuance variants, not new assumptions.

1. Aggregate the root matrices before the projection. Only d source
   coordinates, with d the polynomial LWE dimension, are needed even
   with exponentially many lookup alternatives. In the first version
   one needs at most d propagated errors in the coarse comparison.
2. In the second version the comparison of the selected payload,
   including all the columns, uses **no attachment whatsoever** to
   the coarse comparison. The proof pays statistical translation
   for the actual error. A remaining issue is the earlier change
   of row tags in the presence of the new column randomization.
   I give a factorization of that issue on payload-independent
   matrices below, not an appeal to their security.

## 1. A d-coordinate source

Keep PP Sections 1-2, with

    d=n^c, c>=3 fixed, ell=n^4, Q=2^ell, Delta=Q/2,
    D=Q^3, T=D Q, B=2^(n^2), Bf=Q^2.

M=2^(b+o(n)), b=ceil(h/2) for the scalar input width h in
[n/4,n-3], r=2^floor(b/4), u=4Ew with E=2^o(n), w=2^floor(b/2).
All matrices below have public moduli and prescribed widths.
Use column vectors for the secrets in this note.

Return to the common-root rule in [Q89 Section 2](../two-column-shift.md),
**without** any encoding of group elements. Give each row i one
uniform d-vector alpha_i over Z/Q at the common source. Use the
PP non-source rule also at every former free source leaf, with
independent public matrices per occurrence and per lookup alternative,
shared across rows. The outgoing source label now is

    alpha_i^tr A_g + mu_ig alpha_iw^tr Gamma + eta_ig mod Q,

with fresh independent B-box eta. There is no separately printed
free z at these leaves. Evaluate the full outer label and matrix
recursions. Sum over the same root positions as PP (the j-th
position of the first gadget block for bit j of component l of
the inner column, for all l,j). Call the sum of those label entries
w_i(m) and the transpose of the sum of the corresponding matrix
columns v_m. Let V0 be the M by d table of the v_m. Thus

    w_i(m) = v_m alpha_i + Delta f_i(m) + e_i(m)      mod Q,     (1)
    |e_i(m)| <= H0 <= 2^(2 n^2).

Indeed the middle-node term cancels at each AND, including at the
root; the label error propagates by the same (m0+1) bound as in
PP with m0=d ell, now counting all leaves, which its H0 already
allows. Only **label** arithmetic uses the actual Boolean value of
the left input. The matrix recursion uses public A's, fixed selectors
and public bits including W. Thus V0 is common and independent
of the private row data. Public lookup in an array of independent
matrices, not using one matrix for many different secret shifts,
is material for the next argument.

Call all these fields the coarse data. They exclude every alpha_i.
The ordinary comparison changing one row has bound

    b_root = 2 E(d-1,ell,m_in) + 2 sum_v E(d,ell,m_v),           (2)

using PP Section 4's ordinary LWE bound, now **including the source**
in the sum. Here m_v is d ell times the number of outgoing leaf
instances including alternatives and m_in=(u+1)d ell. At the
source use a single concatenation with the fresh unknown source
secret. At the next vertex the incoming labels already have
independent replacements. Continue in topological order, then
replace the input ciphertexts. The other rows can be generated on
the actual supplied public matrices. The two middle laws agree;
reverse for the other payload. This proves (2) also with the public
V0. Nothing here releases a noise from an ordinary challenge.

## 2. First issuer: at most d pivot errors

Use Q136 directly with Lambda=V0 (canonical entries), b_i=-alpha_i
and w_i from (1). In particular (136.1) holds. Write U V0 C for
the modular diagonal, h0<=d for the number of nonzero entries,
2^v_j for their values and

    A_j = V0 C_j / 2^v_j  in integers,
    (G x)_j = 2^v_j (C^(-1) x)_j mod Q.

A_I is invertible mod Q on the Q136 pivots and V0=A G mod Q.
The new V0 has full-width entries, so the former small bound
on Lambda cannot simply be reused. In integers,

    ||A_m||_1 <= h0 d Q^2.

Use a **smaller** box for the row noise in (136.5), of width
B1=2^floor(3 ell/2), keeping T,D,B unchanged. The two margins are

    D H0 + h0 d Q^2 B1 < T/8,
    tau1 = r h0 B Q / B1 = negl(N).

The first is the all-tape read allowance and the second the total
tag residual translation at one endpoint. All e_i are measured
before adding the row noise.

Specifically draw the independent PP uniform row matrix V and tag
ctag mod T, uniform d by h0 matrix P mod T, independent uniform
base d-vector x, and independent B1-box rho_i. Publish the coarse
data, V,ctag and

    z=G x (canonical, private),
    L_i=P^tr V_i^tr + ctag_i z - D G alpha_i + rho_i,
    K(m)=P A_m^tr,        Z(m)=A_m z                 mod T,

where only L,K,Z of this display are printed. Read A_m L_i+D w_i(m)
minus V_i K(m)+ctag_i Z(m), then apply PP's interval test.
There are just h0 entries of A per address; unlike the general
layout **even directly storing A mod T as a shared bank is legal**.
Alternatively evaluate V0 first by the public formulas. Formula
depth over polynomial-width arithmetic is polylog(n); the global
and batch counts remain (u+1)2^o(n) and 2^o(n), respectively.

For completeness program ctag=V theta+D unit_a+e_tag as in PP
for the selected row a. Set S=P+theta z^tr, remove e_tag,i z by
the stated translation, and observe that the selected source
field now uses only G(x-alpha_a). A supplied independent uniform
l=x-alpha_a suffices, as long as z can be reconstructed for the
columns. The needed input is

    (V0 x)_I = (V0 l + w_a - Delta f_a - e_a)_I mod Q.

It determines z by multiplying by the inverse of A_I and taking
canonical representatives. Thus, for fixed equal-answer payloads,
the full bound is

    2 E(d,4ell,r) + 2 tau1 + gap(coarse data, e_a restricted to I).

Here and below writing a gap denotes a term to bound, not a
primitive. This calculation just uses Q136's coordinate argument
and gives no justification for revealing a root secret. With
h0=0 the columns are empty and no errors are asked for. At all
other ranks the set I is chosen from the actual public data.

## 3. Second issuer: randomize the output column itself

We now **do not use Smith reduction**. In particular all these
operations are independent of any rank condition. Use the same
(1) and independent fresh variables as follows. A parameter k>=1
can be any fixed polynomial in n, for example k=d. Set

    p=d (or a polynomially larger row width),
    H=2^floor(ell/2),  L=Q^2,  J0=2^floor(15 ell/4).

All entries below are mod T unless specified. Here V is a fresh
r by p **binary** matrix, not PP's full-ring row matrix. Draw
a uniform p by k matrix Theta, independent r by k B-box E0
and independent k by M arrays F_lo,F_hi from H- and L-boxes,
respectively. Set F=F_lo+Q F_hi. Draw independent p by M J0-box
N0. Use a uniform p by d matrix P, independent uniform base-ring
d-vector x lifted canonically, and Bf-box rho_i. Denote the
first k-unit column by j. Define the printed r by k tag matrix,
row labels (d entries each), and column matrices by

    C = V Theta + E0,
    L_i = P^tr V_i^tr + (C j)_i x - D alpha_i + rho_i,
    K = P V0^tr - Theta F + N0,           (p by M)
    Z = j x^tr V0^tr + F.                 (k by M)               (3)

Here V0 is lifted entrywise before any fine-ring products. Print
V,C,L,K,Z, coarse data and programs; no other secrets or noise.
Evaluate at m the interval test on

    v_m L_i + D w_i(m) - V_i K[:,m] - C_i Z[:,m].

This equals D Delta f_i(m) plus

    D e_i(m) + v_m rho_i - V_i N0[:,m] - (E0 F)_(i,m).

Indeed the two terms V Theta F cancel, rather than needing
either to be small. For every tape the absolute error has bound

    D H0 + d Q Bf + p J0 + k B (H+Q L) < T/8.                          (4)

The wide independent noise N0 is affordable because V is binary.
No division, approximate matrix inverse or sampling conditional
on an event is required. V0 can be included as d base residues per
address. The d+p+k column residues cost poly(n) bits each; the
fixed formula and lookup prices are exactly of the orders in
Section 2. Both algorithms use PP Section 1 on their respective
payloads, bounded fair coins and poly(N) work. Thus all tapes
produce the exact answers, including arbitrary simulated tables.

## 4. Positive simulation with no coarse error input

For this section compare payloads differing at row a. At each
endpoint consider (3) with the *one* change

    C = V Theta + E0 + D unit_a j^tr.                            (5)

All other algorithms, including field generation from C, remain
unchanged. This is only a comparison distribution. Even here the
extra read error in (4) has magnitude <=D H: D Q F_hi vanishes
mod T. Thus these distributions still have exact reads. The
ordinary real algorithm uses (3), not a specified a.

Inside (5) let S=P+Theta j x^tr. It is independent uniform
conditional on all the other variables (P has no other use).
Equations (3) are now exactly

    L_i = S^tr V_i^tr + D (1[i=a] x - alpha_i) + rho_i
                         + (E0 j)_i x,
    Z = j x^tr V0^tr + F,       K = S V0^tr - Theta Z + N0.

Remove (E0 j)_i x from all the labels at TV cost

    tau2 = r d B Q / Bf.

Given all the coarse coins including alpha_a, l=x-alpha_a mod Q
is fresh independent uniform. Thus L_a now uses just D l, and
all other rows can be generated with their own secrets. The only
unresolved field in this display is Z; the K formula uses the
printed Z, not F separately.

For the first row of Z, instead of x^tr V0^tr use the vector of
canonical residues

    qhat_m = [v_m l + w_a(m) - Delta f_a(m)]_Q.

Importantly, **do not** round the printed Z to the base ring.
Use this qhat plus the two independent noise arrays in fine
units; keep the other k-1 rows unchanged. Recompute K from the
result. At an actual endpoint (1) gives the integer identity

    v_m x - qhat_m = Q t_m - e_a(m),      |t_m| <= d Q + 2.

This identity uses the canonical lift of x and V0 and does not
require access to t_m in the simulation. Conditional on the
other coins, a translation of the first row of F_hi by t
and of F_lo by -e_a achieves exact equality of both Z and K.
By overlap of each pair of boxes and a union bound the TV cost is

    tau3 = M ((d Q+2)/L + H0/H).

No independence of the errors over m is required. In particular
one does not publish an error, a rounding index or the two
summands of F. The high boxes can be wide precisely because
the shift coefficient D kills their multiples of Q. The low
boxes are much wider than the actual propagated errors but
well below Q.

Now generate the *whole* transformed record from the supplied
ordinary coarse data of Section 1. Sample l independently,
use (5), fresh S and the other variables, compute qhat from
the known common answer, and follow the two displays above
with the residual removed. Use this same total postprocessing
even for intermediate coarse data; no claim that (1) holds in
those hybrids is needed. The companion labels and programs are
produced on the actual public A matrices. By (2) and the two
endpoint translations the gap **between the two (5) laws** is

    <= b_root + 2 tau2 + 2 tau3.                                 (6)

Both tau terms are negligible in N. Thus this version removes
the exact error attachment from the selected coarse change,
without conditioning the comparison on any correctness event.

## 5. The price of reaching (5)

The new columns in (3) prevent simply citing PP's first tag
switch. The entire issue before the ordinary payload comparison
can be expressed on **independently drawn matrices**, with no
source, address formula, plaintext or propagated error. This
is accounting of the obligation, not a proposed assumption.

At fixed a, write g_a for the Boolean gap between the two laws

    ( V, F, V Theta + E0 + i D unit_a j^tr, Theta F - N0 ),
                     i=0,1.                                    (7)

Use exactly the widths of Section 3, at the enlarged sizes.
From these four fields one can generate the entire respective
endpoint transition: generate all coarse data from that known
payload, sample independent P,x,rho, use the third field as C
and subtract the fourth from P V0^tr to get K. There is no use
of unknown Theta or E0. This even supplies the reduction with
more information than the observer receives. The actual PP
Real/Sim pair with (3) therefore has bound

    E eta_R + 2 max_a g_a + b_root + 2 tau2 + 2 tau3.              (8)

Here E counts independent generator blocks in the fresh-program
step of PP Section 1. The factor two bounds the two directions
separately. For the leaf's C0 from PP Section 1, the available
per-endpoint budget is 1/(64 C0) once the other terms are below
1/(32 C0). This does **not** show that g_a is that small. In
particular, applying ordinary LWE to the third field and then
generating the fourth with an unrelated matrix would not produce
the displayed joint law. A proof could instead work on (3)
directly; revealing F in (7) is sufficient, not required.

## 6. What ordinary LWE proves for the binary tags

Take p=4 d ell, the precise number of binary digits of a row
of length d mod T. Write Gt for the p by d gadget with one
column of powers 1,2,...,T/2 on each disjoint block of 4ell
rows (zeros elsewhere). Then

    A = V Gt mod T

is exactly uniform, and V is the unique binary decomposition
of A. In particular a full-matrix ordinary challenge supplies
the printed binary V by an efficient deterministic operation.
No uniformity conditional on V is used.

For each i in (7), omit just the fourth field temporarily. Draw
a fresh uniform p-column theta0. For the distinguished first
column of C use

    V theta0 + y + i D unit_a,

where y is the B-box challenge response on A. Generate the
remaining columns normally on V. If y=A s0+e0 then the first
secret column is theta0+Gt s0, uniform even conditional on s0,
and its noise is the required independent e0. The distribution
is exactly the intended one. For uniform y the column is uniform
conditional on the other fields, regardless of i. Thus the
two tag marginals, even including V,F and all other tags, have
gap <=2 E(d,4ell,r) by PP Section 4. In particular this covers
the corresponding printed labels and Z without K and its
derived program material: sample the coarse fields, P,x,rho
independently, and apply (3).

For the complete (7), this same substitution is an **exact**
description at genuine responses. It adds the following term
to the fourth field computed with theta0 instead of the true
first column:

    (Gt s0) F[1,:].

The unknown s0 in this expression is the same one as in the
response. Ordinary tag simulation did not supply it. The
calculation is a boundary of the proof, not a request for an
assumption supplying extra secret-dependent fields. In
particular no part of (6) used such a comparison.

**Verdict.** Equation (6) is a positive change of the error
attachment. Equation (8) leaves a joint tag change open. Section
2 is a separate, smaller use of Q136 that retains the original
tag comparison, but still needs up to d exact errors. Neither
proves unrestricted B or replaces any missing comparison by a
black box. The positive calculations use only the ordinary
generator and ordinary LWE terms in PP. No additional security
experiment is posited as a premise.
