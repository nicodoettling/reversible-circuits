# Accepted shifts for the single positive slot, 2026-12-20

**Keep, conditional reduction.** For [comparison B](../plan.md):10-25,
one can replace [Q11](../positive-slot.md):40-55 by agreement on a
locally selectable part of each law. The common mass can be as small as
inverse polynomial in n. Rejected outputs need no comparison. The
position is needed to select, but **not** to run an empty slot. The
result applies to statistical or computational agreement on the selected
part. This is a new sufficient construction task, not a premise or a
construction of the missing issuer. It does not amplify a bare numerical
TV or computational gap by raising it to a power.

## 1. Weaker target

Use [Q10](../point-slot.md):14-76,283-315 with B=2^m, D=2^floor(m/1024),
q=2^(n^4), R=Z/qZ, Delta=q/2, L=n^2, H=2^L and
(J0,J1,J2)=(2^(3L),2^(5L),2^(6L)). Keep Q11's honest correctness
eta negligible in N, layouts and B^(1-gamma) whole-product length.
Write U and M for
the unmarked and positive marked algorithms in (11.1), at width d'=D
or optionally 4D. For trial public data c=(A',w',t'), allow two
bounded local Boolean rules G_U,G_M. Each sees c, its own key, tape
and output only; extra fresh coins are allowed. U itself does not
use t'. In the real algorithm only the marked branch needs these rules.

For fixed c let p_U(c),p_M(c) be the two acceptance probabilities on
independent uniform keys and fresh tapes. No evaluation of these
probabilities is needed. Draw A', theta', t' independently uniform,
e' from the independent J0 boxes, w'=A' theta'+Delta e_t'+e'. Write

    f(A') = E[p_U(c) p_M(c) | A'],
    g_t(Y) = E_P E[p_U(c) p_M(c) | A'=P Y, t'=P t].

P is a uniform XOR shift of the m-bit rows. The inner expectation
uses the programmed theta',e' draw above. The same shift moves both
arguments, so averaging t' alone at fixed Y is not the g_t condition.

Choose a public tau>=1/poly(n), 0<tau<=1/2. Use either:

* **Exact Q11 width:** Pr_A[g_t(A)<tau] <= lambda negligible in N
  uniformly in t, with A uniform of width D.
* **Fourfold trial width:** E f >= 2 tau suffices. Section 4 gives
  lambda <= 2^(-2D)/tau^2. The outside Q10 premise still uses D.

Here is the only agreement requested. Draw independent uniform keys
u,v and run U(u), M(v,t') independently at c. If either rule rejects
return a common bottom symbol. Otherwise compare

    (c,theta',e', u,          U(u))
    (c,theta',e', v+theta',   M(v,t')).                            (S1)

Require gap beta negligible in N for nonuniform poly(N) tests including
the complete surrounding computation, or TV <= beta. Retain c,theta',e'
also at bottom. Equivalently test
the two successful subprobabilities, **without normalizing**. For
empty-side coordinate y each test integrand on the U side is weighted
by G_U(y) p_M(c); on the M side by G_M(y-theta') p_U(c), with fresh
issuer tapes. In particular S1 compares full lists with the very same
auxiliary key convention as (11.2); merely comparing accepted list
marginals would not suffice. No key from a discarded call is released.

With both rules identically one this follows from (11.2) at width D.
More generally, on the ordinary coupled key coordinate y the two
selected submeasures are dominated by the respective original laws
and each has mass E f. Thus even in TV the reduction needs agreement
only on that much mass; the complements can differ freely. A special
case is an efficiently flagged component of U matching the entire M
law (G_M=1). Existence of an abstract common submeasure is not the
same as having the local rules.

## 2. Shared preprocessing and actual issuer

Integrate the trials into Q11 **before** its J0 smudging, not on top
of a second J0 error. Keep (10.2), the public bucket A,z and the Q11
counter bits b_j (called a_j there), with b_0 the mark indicator,
independent fair higher bits, s_j=2^j. Write b for Q10's private
scalar b0. Set

    W_0=z,       W_j=s_j z + Delta e_t0 for j>0.

Here t0 is the fixed higher-layer address. Use T the next power of two
at least 2n^2/tau. Independently for each i=(j,l), 0<=j<=L, 1<=l<=T,
prepare the following once per bucket, **publicly**, for all its slots.

For d'=D set Y_i=A, C_i=I. For d'=4D choose independent uniform
X_i of size B by 3D and S_i of size 3D by D over R, and put

    Y_i = [A-X_i S_i | X_i],       C_i = [I; S_i].

Always Y_i C_i=A. Use one ambient matrix K=[A | X_1 | ...] (omit the
extra blocks for D). Let I0 inject into the first block, and E_i send
(a,b') to a in block zero and b'-S_i a in block i, zero elsewhere;
at width D use the identity. Then K E_i=Y_i and E_i C_i=I0.
Choose uniform rho_i in R^d', independent J0 box vector h_i and
a uniform XOR shift P_i of the m-bit rows. Give trial i the tables

    A'_i=P_i Y_i,     w'_i=P_i(W_j+Y_i rho_i+h_i).                (S2)

P_i sends e_t to e_(P_i t). All the generating fields can be retained.

In each layer draw T independent uniform keys for U with fresh tapes.
If b_j=0 use all U lists. If b_j=1 let t_j be t at zero and t0
otherwise. At every trial independently draw also a fresh uniform
key and tape for M at P_i t_j. Use a fresh random cyclic order of the
T trials, independent of all draws. At the first simultaneous acceptance
substitute that M call for U, retaining the other U calls. If none
accept substitute at the last trial anyway. Output in **fixed index**
order, not search order. Neither flags nor selection index are printed.
One may also fix the order; independence of the trials is what matters.

Let a_i indicate a substitution and v_i be the key actually used.
For Q10 vector x emit just the programs and the single residual pair

    d0 = b - sum_j b_j s_j,
    r0 = I0 x - sum_i E_i(v_i + a_i rho_i).                       (S3)

Read K r0 + d0 z plus every program on its shifted row. Each selected
call adds W_j+h_i+Delta e_tj beyond the canceled key and rho terms.
The higher points cancel in pairs modulo q. Thus (10.1) holds to
(L+1)T J1 + (L+1)J0/2 < J2 eventually, even on forced selection,
provided the local calls are correct. Do not expose separate key
residuals for the different matrices.

Each Y_i is uniform. At j=0 uniform z makes the trial pair uniform.
At higher j use Q11:93-106's marginal correctness argument with the
same D-column J0 box comparison (gap eps_w): write rho_i=C_i a+(0,b')
with independent uniform a,b', so Y_i rho_i=A a+X_i b'. Add the known
X_i b'+W_j to the challenge, then shift. Omit b' at width D. Only
the one local correctness check is needed. Precharge all candidate
calls, not calls conditional on selection. Hence

    eta_slot <= 2(L+1)T (eta+eps_w).                              (S4)

## 3. Exact reindexing and simulation

Couple the signs and counter as in Q11:108-132: for +1 keep the
high-bit integer sum_{j>=1} b_j 2^(j-1), for -1 decrement it modulo
2^L, and in both cases insert at zero. Off the single negative wrap
(cost 2^-L), the weighted bit changes sum to the required sign.
Telescope one toggled layer at a time,
also changing x by -s_j theta and b by s_j for an insertion, reversing
both for deletion. This preserves d0 and gives the required net change
by (11.6). These are intermediate descriptions only. Under (10.2),

    W_j=A s_j theta + Delta e_tj + s_j e,
    theta'_i = C_i s_j theta + rho_i,
    e'_i = P_i(s_j e+h_i).                                       (S5)

For the zero layer use the comparison's t even on the empty side.
In the proof give the empty layer the same virtual independent M trials
and selection rule, but still output all U calls. This changes nothing.
Split both laws by first simultaneous success in the same independent
order. Prefix pairs must fail and emit U, suffixes just emit U. The
no-success pieces have the same mass and cost at most that mass.

For a successful index i use S1. On either side use its reported key y
in the empty-side formula for r0. Indeed if M used v=y-theta'_i, then

    E_i(v+rho_i)=E_i y - I0 s_j theta.

This is exactly canceled by the insertion change of x. The discarded
U key on the M side is not used. Deletion reverses the comparison.
Generate prefix pairs and check their failures without conditioning:
return zero on any earlier success or on S1 bottom. Generate the
suffix, other layers and other slots with their proper common tables.
No division by a success or prefix probability occurs.

For clarity, to embed S1 fix the layer and target t_j, not its shifted
position. From t' set P_i to the unique XOR shift taking t_j to t'.
Undo it on A' to obtain Y_i. At wider width sample S_i independently,
take X_i from the last columns and set A=Y_i C_i. This gives exactly
the real joint matrix law by a bijection. Sample the original theta,e
independently, form z by (10.2), and use

    rho_i=theta'-C_i s_j theta,       h_i=P_i^(-1)e'-s_j e.

All of (S2) holds. The only change is the joint box translation,
costing at most b_err=B 2^(-L) per endpoint since s_j H/J0<=2^-L.
This is before exposing any field, not conditional on fixed public
tables. Use signed translation with totalized encodings as in Q11.
Generate the remaining preprocessing normally. Q10:201-215 supplies
the larger context from the outer empty input and witness; the toggled
layer's intermediate x,b are computed from these. The changed trial
needs no tape from S1. Reusing the public preprocessing everywhere is
essential. Initial and final Q10 outside comparisons use (S2) directly
without knowing theta,e.

## 4. Failure probability and cost

Condition on the original A,theta,e and fixed target, **not** all the
trial tables. Simultaneous success indicators are independent over
trial preprocessing and private draws. By (S5) the translated key
is uniform and the translated noise costs at most b_err. Thus the
true mean differs by at most b_err from p_t(A)=E[g_t(Y_i) | A],
where t here is the target of this layer. At exact width p_t=g_t.

At wider width E_Y g_t(Y)=E f for every t because Y is uniform
independently of P. Here is the elementary averaging proof. Put
g=g_t and let b(A) be the indicator p_t(A)<tau, of mean lambda_t.
In the joint law Y is uniform independently of S and A=Y[I;S].
For independent S,S' the two projected matrices are independent uniform
when S-S' has full column rank modulo two: an odd D-row minor gives
a right inverse for the corresponding row-vector map over R. The
exception probability is <=2^(-2D) by summing 2^(-3D) over nonzero
binary D-vectors. Thus

    E_Y ( E_S[b(Y[I;S])-lambda_t] )^2 <= lambda_t 2^(-2D).

Cauchy-Schwarz bounds |Cov(g(Y),b(A))| by its square root, whereas
the definition of b and E g>=2 tau give magnitude >=tau lambda_t.
This proves the claimed lambda bound, including the zero case.
No extra external premise is involved.

Outside the lambda tail, tau-b_err>=tau/2 eventually, so no success
costs <=lambda+exp(-T tau/2)<=lambda+exp(-n^2) overall. Averaging
the independent order and summing the T successful pieces gives

    beta_slot <= 2^-L + (L+1)[lambda+exp(-n^2)+T(beta+2 b_err)].

Use this and S4 in Q10:154-156,219 and then Q9 (9.4). All losses
are negligible in N for the stated rates, uniformly for the public h
range, with the original cap, finite sampling and final verification
charges. Include every other call and preprocessing step in the
nonuniform budgets. All generation is bounded poly(N).

The ambient width is poly(n) D; the affine dot product costs
4^(64 log2(poly(n) D)+O(log n))=poly(n) B^(1/8) at most. Trial
instructions use Q10 section 6's shared whole-row lookups, including
shifted address bits. The two choices are looked up by bucket and
column, with the row bit separately, on the fixed schedule. All
extra tables are shared; even D^2 poly(n) entries per bucket fit.
The sum over trials costs O(log n) additional depth. Thus Q11:192-213's
bound poly(n)((I/B) M + I)(B^(1-gamma)+B^(1/8)) still applies
(here M denotes the Q10 column count), on all
five states, rightmost first. Use the same small-parameter conventions.
For T=1 forced substitution has no amplification; random order alone
does not create independent public instances.

**Open:** give short U,M and the local rules establishing S1 and the
overlap rate. No sampled-line construction, external premise analysis
or test is used here.
