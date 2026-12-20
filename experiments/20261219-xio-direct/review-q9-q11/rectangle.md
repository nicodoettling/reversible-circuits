# Q17 rectangle: independent internal review, 2026-12-20

**Keep, conditional.** Independently checked the supplied specification
and then [Q17](../rectangle.md):20-307, SHA-256
`cf6bb66946737ed0f8b4b768541d5992874e47815616c84b05a8ced507515c09`,
[Q10](../point-slot.md):13-121,158-266,
283-315 and [Q9](../common-affine.md):262-282 for December comparison B.
Both signs work. The linear issuer remains open. Two qualifications:
the programmed matrix, not its first D columns, acts on the key;
the proposed modulus is a different parameter from literal Q10
(see below for an exact-parameter option). No comparison of primitive
assumptions is used.

The draft already specifies the new modulus at lines 114-126. Its
error bound (182), K (219), price (268), xi (277) and loss ledger
(288-290) are conservative and valid. At 176-178 and 227-234 read
"slot coins" as x,y,M0,d0,g, not the share-generation tapes or the
challenged issuer tape. At 151-153 the *remainder* after subtracting
the selected pair is common; the T aggregate itself changes.

## Slot and signs

Take the stated even m, B=L^2, D=2^floor(m/1024), P=n^2, C=2^(n^4),
Delta=C^2, q=2 Delta, ell=2n^4+1, R_i=2^((2i+1)n^2) for i=0,1,2.
Use half-open centered boxes; all matrix equalities are modulo q.
Write p=e_s, b=e_t^T, V,W^T of shape L by D+1 with independent
programs Vv=Cp+e and wW=Cb+f. Here v is a column and w a row,
each the negative ordinary vector extended by a last 1. T,X are
(D+1) by L, U,Z are L by (D+1), M is (D+1) square. Let rho be
the Q9 rank-coordinate count, Mcol its column count.

**Proved.** For either mode, with the supplied X,Z,

    VX + ZW + rh = VT + UW + (r-Vx)(h-yW).

Thus for mark bit a the extra matrix is
a Delta p b + a C(p g+d b) + d g. These are outer products, no L
factor. With two linear errors <=C R2 the pointwise circular slot error
is <=2 C R2+C R1+R1^2/4 <=3 C R2 eventually. The final table error
is <=rho C R1/2+3P C R2 < q/4. Subtracting the slots gives the
desired parity since -Delta=Delta. Use nearest-center decoding only
after summing. The two high bits' XOR suffices away from the ties.

For insertion T'=T+sigma C v b and U'=U. Set x'=x-v, y'=y-w,
d'=d+e, g'=g+f, M'=M-v(y-w). Both r and h are unchanged. Then

    X'-X = sigma C v b + v h - v(y-w)W
         = v [g+f+(sigma+1)C b],
    Z'-Z = r w + V(-x w) = d w.

So the single 2C term is on column t for **positive** insertion;
it is absent for negative insertion. Its image under V is 2C e,
since 2 C^2=0. The uniform x,y,M change is triangular and bijective.
After the linear changes refresh d',g' to their honest boxes,
recomputing the marked transcript, at joint cost <=2 L R0/R1.
Do not reveal the original slot tapes or refresh while holding the
old r,h fixed. No conditional-on-r,h box estimate is needed.

## Comparison and simulation

Require comparisons for the full published linear lists under a
programmed L by (D+1) matrix A, at every fixed position and exponent,
using a uniform key k independent of programming. Give the observer
A, the complete witness including error and position, and k; compare
k to k+2^j v (use w^T on the other axis). Require j=0 through 3n^2
inclusive and n^4+1. Both keys are computable in this comparison.
Use fresh issuer coins and a common public instruction schedule.
For honest correctness the matrix and key are independent uniform;
require all L readings and every whole five-state output together.

Fix the outside shares' **totals**, programming, mark placement and
empty-slot randomizers x,y,M,d,g before considering the challenged
key, not all other shares. Each empty slot pair T,U is independent
uniform at these totals because P>=2. For fixed randomizers the
change (T,U) to (X,Z) is a translation, so all X columns and Z rows
are jointly uniform. This proves the honest marginal as well, without
conditioning on another successful call.

Here is the embedding for a changed column or row. Sample the other
axis's programming independently; the supplied axis includes its
witness. Generate the outside base tables and the slot randomizers.
For each signed small coefficient use the binary expansion of its
absolute value; |g_l+f_l|<R1, |d_l|<=R1/2. Handle 2C separately.
For the selected step use the challenge k as the pre-step key for
a positive increment, or k+2^j v as the pre-step key and complement
the test for a negative increment. Return zero on absent increments.
Subtract all preceding
increments on that key to obtain its empty value. Sample the other
empty keys independently, then set

    T=X+xh-MW,      U=Z+r y-V(x y-M).

Use the initial keys in this inversion and reapply exactly the earlier
increments to the other lists when forming the current context.
These are precisely the uniform empty shares. Fill P-2 other pairs
freely and solve for the last at the empty totals. They are unchanged
on the marked side. Generate all other linear lists in their current
modes, including earlier partial changes, using the same V,W.
The other slots, bucket data, outside columns and both spellings
are simulatable as in Q10:201-215. The selected issuer's coins are
never used. The activation and sign of an X step depend only on g,f
and the prescribed sign and position, independently of the V challenge;
for a Z step they depend on d independently of W. Thus one may average
these choices without conditioning the challenge on a rare event.
There are at most K=2L(3n^2+1)+1 steps. For uniform linear bounds
eta_lin,beta_lin this gives

    eta_slot <= 2L eta_lin,
    beta_slot <= K beta_lin + 2L R0/R1.

## Assembly and price

Changing the base bit at rank coordinate l by integer delta_l adds
Delta p b delta_l. Reindex its T by -C v b delta_l and F by
+C e b delta_l, leaving U alone. This preserves Y exactly and
translates uniform T. Keep Y fixed through the columns. For integer
c_j=delta H[:,j], apply |c_j| toggles of aggregate direction
lambda=-sign(c_j); insertion uses sigma=lambda, deletion reverses
sigma=-lambda. This includes even nonzero c_j. Placement and both
matrix-share fibers transform bijectively as in Q10. Only L entries
per F table shift; refresh once after the column telescope.

Let eps_box be Q10:80-100's outside cost with L samples at the
chosen modulus and width R0. Program and undo the two independent
axes separately. These four comparisons use the public matrices only,
not their witnesses. Before Q9's cap charges a sufficient row bound is

    4 eps_box + rho L R0/R1 + Mcol rho beta_slot + eta_load
    + 2 Nslot 2^(-n^2),       Nslot=(I/B) Mcol P.

Here the last term allows bounded placement rounding at both endpoints.
Honest failure is <=eta_load+Nslot(eta_slot+2^(-n^2)). Use Q10's
load bound on the actual Q9 distribution and Q9 (9.4) with verification
and fallback only at the end. Include every surrounding operation in
the nonuniform sizes. All factors are poly(N); the stated box and
placement losses are negligible in N.

At fixed slot number, bit and instruction position on the X arm,
look up both choices by (bucket, Q9 column, within-bucket column)
at price poly(n)(I/B) Mcol L. The public input bit uses (bucket,
within-bucket row) at price poly(n)(I/B)L. Exchange axes for Z.
Use Q10 section 6's simultaneous constant controls, not a row lookup
inside each choice lookup. The r,h entries have the same first price;
one ell-bit product and the P-slot arithmetic have O(log n) depth.
Count each common schedule across all ell bits in L^(1-gamma).
The Y arm is parallel. The total five-state price, rightmost first,
is bounded by

    poly(n) [(I+Mcol)(rho+2)^128 + (I/B)(Mcol+1) L^(2-gamma)].

Shared matrix storage fits. Since rho<=2^(b_Q9/32768) eventually,
the second arm sets the saving gamma m/2 in log length up to o(n).
For Q10's m rounded down to even, xi=gamma/(2^23(d+1)) fits before
Q9 final padding. All tapes have bounded legal syntax, including
overload and finite small-size branches.

## Modulus qualification

The proposed q=2^(2n^4+1) needs the ordinary black-box premise at
that modulus, **not** an inference from q=2^(n^4). If the latter is
fixed literally, the following algebraic variant avoids changing it.
Put c=2^floor((n^4-1)/2), a=2^(n^4-1)/c^2 in {1,2}, Delta=a c^2.
Program both axes at c. Mark r at c p and h at a c b. Use T shifts
of magnitude a c and F corrections a c e b, with F width a c R1.
Take y'=y-a w, g'=g+a f, M'=M-v(y-a w), keeping the x,d shifts.
Now X'-X=v[g+a f+(sigma+1)a c b] and Z'-Z=a d w. Small magnitudes
are <=R1 including the endpoint a|d|=R1. Ask the missing linear
publisher for the extra exponent log2(2 a c) instead of n^4+1,
with error c R2. The slot box charge is <=3 L R0/R1; the cross
errors are <=(1+a)c R1/2+R1^2/4, still within the same asymptotic
budget. The ordinary sample count only decreases and D is unchanged
by even rounding. One may also keep the pre-round Q9 k and noise
rate (then the rate is <=B^(-4)). No linear issuer or general
publication is obtained by this parameter adjustment.
