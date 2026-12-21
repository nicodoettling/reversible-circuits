# Role 2: row admission, and switching all powers together

21 December 2026, 146675c with the direct drafts.
[Checkpoint](shear-checkpoint.md), [plan](../plan.md),
[Q166](../cross-masks.md), [Q167](../direct-cross.md),
[preceding calculation](hidden-rows.md). **Partial.** I can pay for
the admission from a bank tied to the row, but not also pay for the
source translation that way. A different construction below uses an
independent bank of *integer carries on the active tracks*. I get a
joint switch between two warmed tracks under the ordinary input, with
no product comparison. There is a separate, unresolved step to warm
one newly installed track. No estimate for that step is assumed.

Target B: N=2^n, every fixed polynomial source bound, positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), bounded poly(N) generation, same permutation
everywhere on every tape, same n wires and common public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
the entire words given both equivalent descriptions even of unequal
lengths at nonuniform poly(N) size and poly(N) fresh calls, with
negligible-in-N gap. No uniformity claim.

## 1. Parameters

Use Q167, n/4<=h<=n-3, T=2^floor(h/7), M=2^h/T, T^6<=M<128 T^6,
d=n^c for fixed integer c>=3, l0=2 ceil(n^4/2), Z=2^l0, ell the
largest odd integer <=floor(l0/6), q=2^ell and S=Z/q. Write

    lambda=n ceil(log2(log2(n+4))),   L=2^lambda,
    B=L^2,  J=L^4,   JN=Z/L,   a=(d+1)l0.

An X-box is uniform integer in [-X/2,X/2); boxes are coordinatewise
independent except where explicitly reused. All final fields are
mod Z, with canonical lifts for bit expansion. In the following
proofs the only ordinary term is [tracks (1)](tracks.md):

    R0=(d+1)l0+4 n^2,
    Ebox(m,X)=eta0 + m 2^(-2 n^2) + 10 R0 exp(-pi n^4/2)
                         + m R0 d n^2/X.

Here eta0 is the ordinary comparison at Z of a uniform d by R0 matrix
with uniform secret and independent integer errors of weights
exp(-pi z^2/d^2), versus independent uniform responses, taken at
the enlarged nonuniform poly(N) sizes. We need negligible-in-N
eta0. The independent binary combinations, reduction to divisors
of Z and translation of fresh boxes are as in that proof. There
is no call returning a secret, error or opening. All issuer coins
are bounded fair draws.

Use Q167 Section 2's two tracks per row with m0=(d+1)ell, u the
common description width and d1=O(D+log n) the evaluator depth,
D=floor(n/ceil(log2(n+2))^6). Use B-box inner errors. The error
estimate on **each** gadget column is

    B(m0+1)^d1 <= L^3/2

eventually, since d1 log(m0+1)=o(n). All bounds below use this
estimate even on extreme tapes. The two track operations installing
a new description on the unused side and erasing the old one cost
2 Ebox(u m0,B) in total if the affected side is unselected and has
no key-dependent masks during each operation. This last condition
will matter below.

## 2. A bank tied to R: what it buys

For this calculation alone use the bit-expanded last-column Y,H
of [programmed-cross Section 1](programmed-cross.md), width
w0=2T(d+1)ell. In the fully populated middle let v be the centered
new minus old row of H. In integers

    Y v=E+q c0,    ||E||<=L^3,   ||c0||<=w0+1,

with max norms. Take the actual matrices of hidden-rows Section 1:
V iid binary T by a, R1=r+q h0 with J,B boxes respectively, the
other k=(d+1)log2 S rows iid binary, first F column B-box and
other F columns and all N0 entries JN-box. Append one column to V,
one row to A and one row to N as follows:

    x uniform a-column mod Z,      z0,z1 independent B-box T-columns,
    z=z0+S z1,    b=z-Vx,        V'=[V | b],     p=(x;1),
    N=(N0;0)+p R1,              A uniform (a+1) by (1+k),
    C_j=V' A+F-j S e_i e_1^tr,   D0=A R-N.

Here e_i,e_1 are coordinate columns. Keep V',R,C_j,D0 together for
this comparison. A genuine release uses j=0 and (166.3), writing
P0 for its uniform mask and Lf for its coefficient field. Use rho
of width Z/L, allowed since Y is binary. The extra read error is
z R1, of lift norm <=B(J+q B)+S B J since S q=Z. Including the
other terms a bound about Z/2 times the answer, even charging j=1,
is

    S L^3 + (w0+a+k) Z/L + 2 B(J+q B) + S(B+1)J < Z/8.

In particular the extra wide column b does not multiply an
independent JN-box in this bound.

**Proved joint comparison for this altered bank.** Its j gap is at most

    2 Ebox(T,L) + 2 T L/B + 1/B.                              (1)

At both ends program V=[Bits(W) | Bits(W s+eta+S e_i)] for W
uniform T by d mod Z, ordinary secret s and L-box eta, at the
displayed ordinary costs. The comparison map can form the bank from
the supplied V alone. With g_Z the vector of powers starting at 1
and G_Z the d-block version, put l=(-G_Z s;g_Z). Then V l=eta+S e_i.
In the programmed j=1 law substitute the following translated coins
from j=0:

    A[:,1] += (l;0),    x += l,     F[:,1] -= eta,
    z0 += eta,          z1 += e_i.

The column b is unchanged. The two changes in A R and N coincide
exactly, including both parts of R1, and C_1'=C_0. Only the three
boxes cost anything. This proves (1), even keeping the actual R.
It does not prove (166.1) for the original independent noise.

**Why I do not use (1) as the missing step.** In the j=1 law set
Aeff=A-p e_1^tr. Conditional on the other coins except A this is
uniform, and

    D0=Aeff R-(N0;0),
    C_1=V' Aeff+F+(z-S e_i)e_1^tr.

In (166.3) take X+=e_1 v^tr, r-=E^tr, h0-=c0^tr. Keeping K
by P0-=Aeff[:,1] v^tr now requires

    rho -= (F[:,1]+z0) v^tr + S z1 v^tr

to keep Lf as well. The first three box costs (low, high, small
rho translation) total at most

    M/L + M(w0+1)/B + 2 T w0 B q L/Z.

The remaining S z1 v^tr is not paid by this bound. This is the
same issue if r,h0 are called low and carry banks but reused in N.
An *independent* row g in place of R1 in N leaves (l;0)(R1-g)
in the first reindexing. These are forward identities, not claims
about the comparison of other choices of banks.

## 3. A different issuer: retain the entire first gadget block

Drop C,O,R,A and the auxiliary column of Section 2 altogether. Each
track j now contributes **all ell columns** in the first block of
the evaluated gadget matrix at every address. Number powers by
t=0,...,ell-1. Let Y have M rows, each such evaluated column expanded
into (d+1)ell individual bits, in fixed track, power, coordinate and
bit order. Its width is

    w=2 T(d+1)ell^2.

For a genuine track j with key (1,k_j), let h_{j,t} be a w-column
supported just at its power t and with entry [2^r (1,k_j)_b]_q
at coordinate b, bit r there. For its actual computed bit column
f_j of length M we have

    Y h_{j,t} = 2^t f_j + g_{j,t} mod q,    ||g_{j,t}||<=L^3/2. (2)

Indeed the GSW identity before selecting a column has the full
gadget on the right, with first block multiplied by the leading
key coordinate 1. The error recursion of Q167 bounds every column,
and bit expansion preserves each dot product mod q.

Define the following ell+1 columns on a **single** genuine track:

    u_{j,-1}    = h_{j,0},
    u_{j,t}     = 2 h_{j,t}-h_{j,t+1}     (0<=t<ell-1),
    u_{j,ell-1} = 2 h_{j,ell-1}.

Call U_j the w by (ell+1) matrix of these columns. Each Y U_j
entry has a lift mod q bounded by 2 L^3: the first includes one
unscaled bit, the intermediate columns cancel it with weights
2 and -1, and the last uses 2^ell=0 mod q. No paired equality is
needed for this single-track bound. All these columns are private.

Choose a fair active side at each source row as in Q167. Let H have
row h_{j,ell-1}^tr there for the selected j. The real sampler draws
the following mutually independent coins, besides its tracks:

    V iid binary T by a,         P uniform a by w mod Z,
    N0 iid JN-box a by M,        rho iid JN-box T by w,
    Theta_j iid B-box T by (ell+1) for each selected track j.

Say a track is warm when it has a Theta_j term. Real warms exactly
the selected tracks. Each such bank covers **all** T output rows.
Publish the tracks, V and just

    Lf = V P + S H + rho + S sum_{warm j} Theta_j U_j^tr,
    K  = P Y^tr + N0.                                           (3)

Do not publish the separate summands, Y's private coefficient
columns, the warm set or any unmasked bank. The reader uses the
standard open interval (Z/4,3Z/4) on the requested entry of
Lf Y^tr - V K. About Z/2 times the selected answer a bound on the
lift error, even with one extra genuine warm track, is

    S L^3 + (w+a) Z/L + 2 S(T+1)(ell+1) B L^3 < Z/8            (4)

eventually. In particular warming does not require knowing or
privately checking an error norm on an ordinary input. It uses
the genuine key in the actual algorithm. On a dummy track there
is no U_j term at all.

## 4. A complete change of the selected track *when both are warm*

Fix a row i, order the old and new genuine tracks o,n' by the fair
side permutation in Q167 and suppose both are warm. Leave all
other tracks and their banks in place. The gap of the entire
publication for switching just the selected H row is at most

    2 Ebox(T,L) + a M ell L^4/q + 2 T(ell+1)(2a+2)/B.           (5)

The first term includes both directions of installing one ordinary
tag. The claim is conditional on both tracks being warm, not on
guessing a favorable choice of their bank coins. In particular
the extra warm track can be at a different side from the selected
one. It is not being challenged as an ordinary input here.

Program V as in Section 2, this time with offset (Z/2)e_i in place
of S e_i. This costs Ebox(T,L) at each end and does not change the
width. Given V one can compute every field of (3) using one's own
track coins. In the programmed law V l=(Z/2)e_i+eta mod Z. Put

    b=floor([l]_Z/S),         b=sum_t 2^t b_t,

with each b_t binary of length a. There exist integer columns
alpha,c of length T with

    V b = (q/2)e_i + alpha + q c,       ||alpha||<=a+1.         (6)

Indeed write [l]_Z=S b+r with 0<=r<S entrywise. Then alpha can
be taken as (eta-V r)/S. It is integral by the programmed relation
and bounded as claimed since L<S. This is a partial carry at a
coarser precision: no error term of size L enters the bank shift.

Now let d_t=V b_t - 1_{t=ell-1} e_i. The following identity is
over **integers**, not just after evaluation. With p_t denoting
coordinate columns of length ell,

    sum_t d_t p_t^tr = alpha p_0^tr
      + sum_{t<ell-1} gamma_t (2 p_t-p_{t+1})^tr
      + 2 gamma_{ell-1} p_{ell-1}^tr,   ||gamma_t||<=2a+2.     (7)

Set gamma_{-1}=0 and

    gamma_t=(d_t-1_{t=0} alpha+gamma_{t-1})/2.

The numerator is even: the partial weighted sum through t minus
alpha is divisible by 2^(t+1) by (6), and its quotient is gamma_t.
At t=ell-1 this quotient is c, not necessarily zero. The bound
follows by induction from ||d_t||<=a+1 and (6). In particular
retaining the doubled last column of U_j is necessary for this
identity as stated.

Write G=[alpha | gamma_0 | ... | gamma_{ell-1}] and
v_t=h_{n',t}-h_{o,t}. Use the following joint translation from
old-selected to new-selected samples:

    P' = P - S sum_t b_t v_t^tr,
    N0'= N0 + S sum_t b_t (g_{n',t}-g_{o,t})^tr,
    Theta_{n'}' = Theta_{n'} + G,        Theta_o' = Theta_o - G.

Nothing else moves. The addresses are paired for the **same**
row i, so by equivalence the f columns in (2) agree for all t.
Thus K is literally fixed mod Z; only binary coefficients multiply
the propagated differences in the N0 translation. For Lf the
change from H,P equals -S sum_t d_t v_t^tr. Equation (7) says
this is -S G (U_{n'}-U_o)^tr, exactly canceled by the two bank
translations. There is no rho translation or change to the public
tracks. The uniform P remains uniform conditional on all the
programming and track coins. The independent boxes of N0 cost
at most a M S ell L^3/JN and those of the two banks cost the last
term of (5). This proves (5) with no right program, product gap
or tag secret supplied to an ordinary comparison. It is important
that the coefficients multiplying g in K are b_t, not the
potentially q-sized b.

For a boundary check, the bottom direction h_{j,0} need not
evaluate to zero even with zero encryption errors: it evaluates
to f_j. Its bound of one still fits (4). A wrap at the top
produces the last factor 2 in (7) even when alpha=0. When the
two answers are both one, every power in (2) still cancels in
K, not only the top power.

## 5. The first missing step and its exact support

A mask cannot just be assigned to an inactive ordinary challenge.
The track being installed in Q167 has no known key then, and an
arbitrary dummy evaluation need not satisfy (2). The valid order is

    install a cold genuine track instead of the dummy;
    warm the new genuine track;
    apply (5);
    cool the old genuine track;
    erase the old cold track to a dummy.

I can isolate the second and fourth changes as follows. No extra
comparison is an input to the proof. This describes the part of
the bound I could not estimate.

Fix a single genuine track and include its actual public arrays
and **all its genuine track coins** in the comparison below.
Let m0=(d+1)ell as above, h* the length m0 private vector of the
shifted key bits' coefficients (the nonzero block prescribed for
each h_{j,t}, i.e. powers times key coordinates, not bits of the
key). Let Y_t be the M by m0 binary block of Y for that power of
this track. Use the following three possibilities (Y*,s*):

    bottom:    Y_0,                  1
    adjacent:  2 Y_t - Y_{t+1},      1       (0<=t<ell-1)
    top:       Y_{ell-1},            2.

Thus Y* has entries in [-1,2], and s* Y* h* always has centered
norm at most 2 L^3 mod q. For each of these actual single-track
laws, consider the two outputs j'=0,1 with the track arrays, fresh
iid binary V, and

    L* = V P* + rho* + j' S theta s* (h*)^tr,
    K* = P* (Y*)^tr + N0,                                     (8)

P* uniform a by m0 mod Z, theta an independent B-box T-column,
rho* independent (Z/L^2)-box T by m0 and N0 independent JN-box a by M.
Define omega to be the maximum actual Boolean gap for (8), over the
relevant single-track choices, descriptions and these cases at
enlarged size. The test in (8) can also be given the fixed pair of
descriptions. The other track's key is not needed to define (8).
The supplied coins include the key and thus determine h*. This
is a stronger interface than simply giving the public arrays.

**Reduction including the shared table.** To add one mask to (3)
on an unselected genuine track, in the adjacent case use (8) in
the two coefficient blocks as

    Lf_t     = 2 L* + V Paux + rho_t,
    Lf_{t+1} = - L* + rho_{t+1},
    K part   = K* + Paux Y_t^tr.

Here Paux is fresh independent uniform of the same size as P* and
rho_t,rho_{t+1} are fresh JN-boxes. Add all other required terms
of Lf, including any previously admitted masks. This is why (8)
includes the genuine coins of the **same** track. The gap averages
over their genuine draw; they are local coins at the warming
step, never supplied by an ordinary challenge.

The pair of effective uniform matrices is
(2 P*+Paux,-P*) with determinant one in the two coordinates,
so its law and the whole shared K are exactly right. The extra
errors (2 rho*,-rho*) can be dropped at TV cost at most
3 T m0/L per endpoint, conditioning on rho*. For the bottom
and top insert L* directly in the corresponding block with a
fresh JN-box, at most T m0/L per endpoint. In every case form
all remaining P blocks independently and add their products to
K **without** a second N0. All other masks and selected terms
are now computable. The one-mask charge is <=omega+6 T m0/L.
The small width of rho* is a proof device, not a change to the
printed issuer. In particular (8) does not assume free noise
on the directions outside the selected blocks.

There is some exact freedom in this last step. For a fixed track
in (8), any independently sampled integer a-column r of norm <=B
can supply theta=V r instead: translate P* by S r s* (h*)^tr.
Then the only change needed to K* costs at most

    2 a M B L^4/q

by translating N0, using the bounded residue of s* Y* h*. This
also holds in the presence of previously sampled independent
masks. It pays for combinations of the actual rows, not for the
independent theta in (8). Nor can the alpha and gamma in (7) be
treated as independent samples of that form. I do not have a
forward proof of the required activation with an independent bank.

**Alternative without coins.** In one comparison keep all ell
power blocks of this track in their original order, use their
concatenation in place of Y*, take P*,rho* of the corresponding
width (rho* width per entry JN), and shift by S Theta_j U_j^tr
restricted to these blocks. Include the actual public arrays and
**no** track coins. Write omega_all for the corresponding maximum
gap. Copy those Lf blocks exactly; the track being warmed is not
selected, and it has no other mask. Add the independently sampled
other P blocks' products to K* without adding another N0. This
gives the entire law and replaces (ell+1)(omega+6 T m0/L) by
omega_all in (9). It does not by itself estimate omega_all.

## 6. Bound, price and status

For the all-powers issuer (3) the complete scalar bound derived
here is

    T [ 2 Ebox(u m0,B)
      + 2(ell+1)(omega + 6 T m0/L)
      + 2 Ebox(T,L) + a M ell L^4/q + 2 T(ell+1)(2a+2)/B ].    (9)

The fair permutation of the two assigned descriptions makes
the endpoints real, not a particular marked side. The two
ordinary track changes use no U_j of the challenged side. All
other work and all conversions to program words are common
postprocessing or use the known genuine coins at the indicated
intermediate stage. Apart from omega and the ordinary terms the
bound is negligible in N: log L/n diverges,
log L=o(log q), and T,M<=N. One needs a negligible estimate,
not merely a constant. Formula (1) is for a different candidate
and is not invoked in (9).

In (3) all w coefficients of each Lf row are actually printed
as needed in the scalar program, including the sum of the masks,
not a call to a hidden reader. V is T by a; the only table of
arbitrary address entries is K with a rows. Every Y bit is a
specified bit of the same evaluated GSW matrix as Q167, at cost
2^o(n) for a fixed track including its constants. Retaining the
entire block multiplies the number of terms by ell compared with
the bit-column version. With w=T poly(n) the long total still costs
T^(28/5) 2^o(n) by Q167 Section 4, including coefficient selection
by the row inputs. The V K total costs (M+T) poly(n), including
literal table bits and the selected V entries. There is no
separate carry, mask, seed, addressed side channel or T by M
table to print. The total 2^(6h/7+o(n)) fits the common
2^floor(7h/8) padding eventually; all sampling and arithmetic
are bounded poly(N). Use Q167's fixed interval, tie and common
finite startup conventions. No selection on a good event is
used for correctness.

With the separate upper transfers of Q167 Section 5 the same
xi0=1/8, alpha=1/65 and eps=1/9360 would apply **if** the
remaining step were proved with negligible loss, together with
negligible ordinary terms at the enlarged sizes. Any polynomial
number of fresh calls still costs that many single-call hybrids
on complete words given both spellings. The unmet obligation
is to warm an initially cold, genuine, unselected track in the
joint publication, or avoid doing so; (8) with the coins and
width specified above is one sufficient bound to prove. It is
not a proposed premise. The switch (5) solves the two-warm
middle only. **No unrestricted B proof.**
