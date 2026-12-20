# Q82. A plain random matrix and independent row labels

20 December 2026. **Author proof of a conditional reduction.**
[December B](plan.md), not a uniform bridge. This concerns
unrestricted input sizes at the scalar interface. It combines
the [symmetric split](review-q9-q11/squares.md) with a new
matrix split. There is only **one** iid binary matrix. Its
columns have no tensor structure. The same matrix acts on
all the columns of the label table. Section 2 removes even
the dense private coefficients: the private data are now
just a mode bit and iid symbols, one per row.

The task below is a construction target, not a premise.
I retain just the ordinary binary terms in [Q81](single-squares.md)
and the separate outer terms. All operations on tables are
binary. Use bounded poly(N) generation, including for all
unprinted fields and simulations, nonuniform poly(N) tests
and negligible-in-N gaps at all enlarged sizes.

## 1. Sufficient publisher with no dense private argument

Use the n,h,b,J of [Q80](quadratic-blocks.md). Specify a
dyadic 0<d<=1 with log2(1/d)=o(n). Take P a multiple of
four, tending to infinity with P(1+log2(1/d))=o(n), e.g.
four times the positive integer part of the square root
of n/(1+ceil(log2(1/d))). Set

    delta=(d/8)^P,     M=2^ceil(log2(256 J n^2/delta)),
    S=2^floor(b/80),   B=S^2,      C=M/B,
    k0=2^(2 floor(b/5)),  k=2^(2 floor(5b/12)),  K=4k,
    R=C-K,             p=1/sqrt(k0).

Work at large n. A row label is absent with probability
1-Bp, and equals t in [B] with probability p for each t.
Its expansion is zero or the unit vector at t. This law
uses exactly bounded fair tapes. Use independent labels
throughout an array. A pair e=(a,b0) consists of K and R
such rows, respectively. In the following X is a public
iid fair R by K matrix. Put

    F_X(e) = X a + b0.                                            (82.1)

Every object on the right is a bit array, using the expanded
labels. No secret linear seed is required. The same matrix
acts on every column. Here is the full remaining task:

* Draw two iid e,e' and X independently. Put
  V=F_X(e)+F_X(e'). Compare the entire outputs of a
  publisher on (X,V;0,e) and (X,V;1,e') with gap beta
  negligible in N. Include X,V,e,e' and all public bank
  coins. The two values of mu V+F_X at these inputs agree.
* At uniform independent R by B table Y, iid fresh e' and
  V=Y+F_X(e'), use just the publication on (X,V;1,e').
  Let f_(X,m)(Y) be the mean sign of its reading at m over
  e' and all bank and publication coins, keeping X,Y fixed.
  Require

      E_(X,m) |E_Y f_(X,m)(Y) (-1)^Y_m| >= d,                    (82.2)

  for m uniform on [R] x [B]. There is no separate accuracy
  demand in the comparison itself.

Use [Q80 Section 3](quadratic-blocks.md): one public bank
built from the public inputs and public coins; independent
response coins, a fixed sign of a whole product of five-state
letters and worst-case summed option count M^(1-gamma) 2^o(n),
gamma>0. The private procedure receives just one argument.
Nothing here assumes that the two recordings can be computed
from one another.

**Literal price.** The K terms of X a use one row lookup
and the requested a label per term; an equality test against
an address column costs poly(n) options. The b0 term can
split t into (x,y) in [S]^2 and scan the two unit flags as
in Q81, with zero flags on absence. Thus K+R S up to
poly(n) suffices, exponent at most 79/80+o(1) in b.
This just computes the value, not a private program.
The small sizes are immaterial under the finite convention
of the scalar handoff.

## 2. Passing through a full random dictionary

For now let H be one iid C by K bit matrix. Use dense
uniform K by B coefficients U independent of the labels E
of C rows, and write

    D_H(U,E) = H U + E.

Use the same comparison with W=D_H(U,E)+D_H(U',E'),
with both openings disclosed, and the same utility criterion
on C by B tables. The publication inputs are now H,W and
one (mu,U,E). Section 1 implies gap <=beta and average
absolute correlation >=d/8 at this interface.

Write H=[H0;H1], separating the top K rows. If H0 is
singular, publish the same dummy at either opening.
Otherwise set

    X=H1 H0^(-1),    V=W_bottom + X W_top,
    y=mu W_top + H0 U + E_top.

Print the K by B table y as private-program constants
in a fixed order. Issue Section 1 with X,V and just
(mu,E), splitting E into its top and bottom labels.
Return the top answers from y. At a bottom address multiply
the sign of the Section 1 answer by (-1)^(X y)_m. Indeed
the residual bottom table after adding X y is exactly

    mu V + X E_top + E_bottom.

The bank needs no row-dependent fields to compute X,V.
Reading y at the top and the dot product at the bottom
costs O(K B poly(n)) options by a full scan, an exponent
5/6+1/40<1. Use the parity and whole-product conversions
of [Q80 Section 1](quadratic-blocks.md) and a top/bottom
test. Address reindexing at a bottom read is a public
fixed substitution in each bank option, not a separate
copy per possible row. Use a common padded format on all
branches.

For comparison, conditional on invertibility draw H0
uniform invertible, put H1=X H0, and draw both coefficient
matrices independently. Build W from the two openings.
Then V is the supplied table and y is identical in the two
publications. This embeds the entire Section 1 test including
the other opening and the additional fields, with the right
conditional law. One can avoid conditioned draws altogether:
draw H0 unconditionally; on failure of invertibility return
a common test value, otherwise complete as above. The
condition need not be paid for by a ratio of gaps.

For utility at fixed H with invertible top, the linear map
from the uniform target Yfull to (y,Y) with

    y=Yfull_top,   Y=Yfull_bottom+X y

is a bijection. The inputs to the marked procedure below
the top depend only on X,Y and fresh coins. The two signs
(-1)^(X y)_m in the reading and the target cancel. Thus the
bottom singleton coefficient **at this H** is precisely
the one at X, not its average over other X. The probability
of invertibility is product_(i=1..K)(1-2^(-i)) >=1/4
by separating the first factor and using the sum bound on
the others. On this branch X is iid fair. Since R/C>=1/2
eventually, the asserted gain follows. No guarantee at a
matrix conditioned by an ordinary binary comparison has
been used.

## 3. Random matrices that add to a prescribed calculation

Keep the base A, rate p and four independent streams of
Q81 Section 4. In one link their target is

    Ybase = (D1+D2) D3 + D4 = L w + Ebase,

where the C by B interpretation of L w multiplies each
row (a_m,a_m tensor a_m) into the same coefficient string
w=(s4,(s1+s2) tensor s3). Stack the B sets of columns
of L **horizontally** in a C by l0 matrix L* with

    l0 = B (k0+k0^2) = M^(33/40+o(1)).

Take w* of shape l0 by B with w in the t-th block of
column t and zeros in all other blocks. Then L* w*=L w.
The smaller B here is deliberate: l0=o(k) since 33/40<5/6.

Choose once per attempted scalar compiler, independently
of A, iid fair matrices

    G, Z0 of shape C by 2k;   T of shape l0 by 2k.

Set

    Z1=Z0+L* T,             H_j=[G | Z_(a(j))].

Index the P shares by j=(a(j),i(j)) in {0,1} x [P/2],
in a fixed cyclic order. Each H_j separately is iid fair
even at fixed A,T. Use all matrices across all rows and
links in the attempt. They can be used without printing the
unneeded matrices inside an individual program.

If T has full row rank, compute a right inverse J_T and
put v=J_T w*. Otherwise put v=0. Failure costs at most

    tau_T <= 2^(l0-2k)

by a union bound over nonzero row combinations. Do not
condition the comparison or the pilot on this event.
Choose a uniform split v_1+...+v_(P/2)=v, each matrix
of size 2k by B. Then, outside failure,

    sum_j Z_(a(j)) v_(i(j)) = (Z0+Z1) v = L* w*.

At any one position v_i is uniform even at fixed base,
A,T,G,Z0 and labels; P/2>=2. Its repetition at the other
member with the same i is intentional, including on failure.

There is a second, different independence fact. Given A,G
and the coset of Z0 modulo

    U_A = { L* T' : T' any l0 by 2k matrix },

Z0 and Z1 are independent uniform on that coset. Indeed
the independent shift L* T is uniform on U_A by equal
fiber sizes. This includes L*=0. Merely choosing the two
matrices to have a fixed sum would not give this property.
No matrix conditioned on the right-inverse test is used here.

## 4. Forming the iid row labels

Use the paired labels and cyclic masks of [the symmetric
split, Sections 4-6](review-q9-q11/squares.md). Here are
the details and parameters for the changed dimensions.
Let l=P/2, alpha=1/sqrt(k). Within each row of B offsets
the union of the four original proposals has independent
indicators of rate h0=1-(1-p)^4. Call its size t0. If
1<=t0<=l assign its offsets uniformly injectively to a
fixed partition of the P slots into l pairs. At each
assigned site put a fresh fair bit and that bit plus the
actual Ebase entry in the two slots, respectively. Use
zeros elsewhere, including at t0>l. Denote the resulting
tables by D_j^*. All nonempty proposal rows are occupied.
The total truncation probability in one link is at most

    tau=C (4 exp(1) B p / l)^l.

For g=Pr[t0=0] and rho=E[t0 1[t0<=l]]/(P B), put
q=(p-rho)/(2g). In each empty row choose at most one
cycle-edge and offset pair, each of the P B choices with
probability q, none otherwise. Denote the resulting edge
tables by F_j, with edge j from j to j+1 cyclically.
Since rho<=4p/P, Bp=M^(-7/40+o(1)), P Bp=o(1), we
have p/4<=q<=p eventually and these are valid probabilities.
Use independent draws between rows. Set

    E_j=D_j^*+F_(j-1)+F_j.

This has exactly the label law in Section 1 at each j.
At a given offset the three disjoint contributions have
probabilities rho,gq,gq. The assigned bit at j is fair
even given the actual correction. Hence the marginal
factors across rows even at fixed A and base linear seeds.
No independence between j's is asserted.

Take independent uniform 2k by B edge coefficients r_j,
and put

    U_j = [ r_(j-1)+r_j ; v_(i(j)) ],
    M_j = G r_j + F_j,
    Y_j = H_j U_j + E_j
        = Z_(a(j)) v_(i(j)) + D_j^* + M_(j-1) + M_j.             (82.3)

The last identity holds on every branch. The sum of Y_j
is Ybase outside the two failure events. Issue the P ordinary
responses, each at an independent uniform W_j with its own
bank coins, shared across compiler rows as in Q80. Combine
their output signs by multiplication.

## 5. Whole-publication changes

For the ordinary base and edge comparisons use respectively
Q81's eta0 at k0 with M samples and eta1 at k with C
samples. The fact that **G is the same at every offset**
does not require a stronger comparison. With

    a0=k/2,      zeta=(exp(1) (4+P) M p/a0)^a0,
    eta_sq=B (eta1+2^(-k/2)+zeta),

the replacement of each masked edge by an independent uniform
table costs eta_sq, in reverse edge order. The same charge
suffices to replace D_H(U',E') by uniform at any one j
with fresh independent uniform U' and iid labels E'.

To see this, generate a one-event row by scanning the B
offsets (or P B edge-offsets) on unoccupied rows, with hazard
p/(1-i p) or q/(1-i q) at zero-based index i. Replace in
reverse order. The earlier occupancies are generated from
the proposal and label tapes independently of G. The chance
of having more than k/2 occupied rows is bounded by zeta
by the subset bound on independent row indicators of total
mean <=(4+P) M p. Here M p/k=M^(-1/30+o(1)).
Off those occupied rows the fresh hazard is at least alpha
and below 1/2. Apply [the forced-set proof](binary-route/selector.md)
Section 1 to G, adding independent bits of probability
(hazard-alpha)/(1-2 alpha) on free rows. The challenge
supplies **all of G** and the one response. All preceding
offsets on G can be rebuilt with fresh independent coefficients,
as can the other uses outside this replacement. The other
2k rows of U' contribute a known translation when needed.
At an edge replacement the same supplied column is used at
both incidences in (82.3). No earlier occupancy or other
coefficient needs the challenge coefficient or its proposals.
The direction of scan is essential; later outputs already
have independent uniform values.

Program W_j=Y_j+D_(H_j)(U',E') by this change and then
switch the publication using Section 2. To check the latter
in context, take the supplied H_j=[G | Z_a], the two
openings, W_j, coins and the publication. Draw A and T
independently. Set Z_(1-a)=Z_a+L* T. This is the correct
joint law also when a=1, by translation of the independent
uniform matrix. Use the elementary conditional generator in
[the symmetric split Section 6](review-q9-q11/squares.md)
on the supplied E_j: at each row reweight the binomial
masses of t0 by the likelihood of its specified label, then
sample the proposal subset, pair assignment and fair bits
or the incident edge accordingly. The linear seeds remain
independent. Concretely a specified present offset has
likelihood 2q, t0/(P B), 0 in the cases t0=0, 1..l, >l;
an absent label has the complementary probability summed
over offsets. Conditional on a proposal the four bits use
their ordinary nonempty pattern law. An assigned fair bit
can be set to realize the requested entry on either leg.
This samples only the compiler's own coins, not any
conditional law of an ordinary decision comparison.

Use the supplied bottom half of U_j as v_i, drawing the
other P/2-1 components uniformly with the required remaining
sum. Use the supplied top half to set r_j after drawing
r_(j-1), leaving the other edges fresh. These are exactly
the two conditional laws, even at P=4 and on right-inverse
failure. Rebuild all other fields using the repeated v_i
at its other occurrence, the same base draws at every use,
and the actual shared matrices and banks. In particular
there is no need to change two publications at once because
their inputs are correlated. Independent pilot computations
can be made on these matrices before downstream selection.
This proves the Section 2 charge at an **average** input,
not an input conditioned on a good pilot or rank.

After all publication changes only (82.3) is needed from
the ordinary share draws. Replace all the edges as above.
The cycle incidence on tables has kernel the constant
tuples and image the tuples of sum zero. Thus we get a
uniform split of Ybase after paying tau+tau_T. Simulation
of this entire link now needs only Ybase and the matrices:
draw a uniform split, generate the marked arguments afresh
per share, and issue with each programmed column. A sufficient
one-sided charge is

    a_link <= P(2 eta_sq+beta) + tau + tau_T.                    (82.4)

This includes the rank failure even though the same T is
shared. A union bound per link is harmless. As in the
symmetric split, all finite conditional draws can use
interval rounding with n^2 plus ceil(log2(number of choices))
bits, charging poly(N) 2^(-n^2) overall, also for reductions.
The ideal formulas below omit this additive negligible term.

## 6. The same addresses must be useful

For fixed A,T,G,Z0 and address m let c_a be the signed
singleton coefficient at m of the Section 2 marked program
for [G | Z_a], as in Q81. Its dependence on the fixed data
is **only** via this one matrix and m. Let c be the singleton
of the product of all P signs in the link simulation, at
the same fixed public data. A uniform split of a uniform
table gives iid uniform summands after averaging the total.
Again the marked coins are independent, so

    c = c_0^(P/2) c_1^(P/2).

This is not generally the P-th power at a single H. Even
positive average utility at each of two correlated matrices
alone would not guarantee overlap. Instead fix A,G,m and
the coset in Section 3, not T. Given these data the two
absolute coefficients are iid, say with law Z in [0,1].
Thus by Jensen twice,

    E |c| = E [ ( E[Z^(P/2) | data] )^2 ]
          >= E [ ( E[Z | data] )^P ]
          >= (E Z)^P >= (d/8)^P.

The final expectation includes a uniform address; the law
of [G | Z0] is exactly that of Section 2. Zero coefficients,
including all singular-top matrices, are allowed. The pilot
estimates the **product simulation** at its actual matrices,
with T fixed in each attempt. The inequality was used only
over the initial draw. No conditional security premise is
needed for a chosen T, a coset or an eligible attempt.

Apply Q80 Sections 4-5 with these joint matrices replacing
A in the pilot, delta as above, and

    a_star = 8 F K_trials a_link + (5 T_sched V_names + 8 F K_trials) eta0,

where F,K_trials,T_sched,V_names denote Q75's count,
trials, schedule length and boundary count. Ordinary base
changes use the supplied A and regenerate the whole matrix
split and pilots, using the changed stream only through its
value. All marked inputs are coupled from Ybase after the
switches. Q75's eight independent links and the same threshold
test therefore apply with no change in powers. All costs
are poly(N); P, trial counts and outer sign conversions use
only 2^o(n) factors at the scalar interface. The full scalar
cost permits any fixed strict saving below

    min(gamma, 1-5/6-1/40)/2

before the remaining handoffs. Use [the array](binary-route/array.md)
and [outer](review-q9-q11/outer.md) terms exactly as in Q80.
In particular the conclusion conditional on Section 1 concerns
fixed-size words on the original wires with verification and
fallback, all tapes, and nonuniform complete-word tests with
both input descriptions and polynomially many fresh calls,
not just a bit test at a random address.

**First open step.** Issue the short program for (82.1)
with the full comparison and (82.2) together. The projection
in Section 2 eliminates only the dense private coefficients.
Even though the two label matrices are iid, the observation
retains their order. No proof that the literal representation
can be used for this purpose has been established.
