# Q160 Sections 1 and 2: rank law and bounded coins

21 December 2026 on 146675c with the experiment delta.
[Draft](../fair-tiles.md), (160.1)-(160.3). **Keep** the
rank identity and both precision arguments. No blocking
error. The frequency version should explicitly round its
final CDF too; frequencies can give non-dyadic ratios.
Section 3 below gives a direct uniform alternative with
negligible error and no frequency estimation. Scope here
is the discrete distribution identity only.

## 1. Independent check

Use h=h0=n^2, m=W^2, lambda=m delta. In the smaller
choice of k_b, lambda<=2^(1-3b/32), and b=Omega(n).
Thus h lambda=o(1), W>4h eventually. The larger k_b
only improves the bound. The rank law mu has
mu_0=(1-delta)^m>=1-lambda and tail at i bounded by
lambda^i since rank is at most weight. Extend the
truncated v in (160.2) by zeros beyond h. For i<=j<=h,

    pi_(j-i)/pi_j = product_(t=0)^(i-1) (j-t)/(h-j+t+1)
                   <= h^i.

Inductively the subtracted mass at j is at most
pi_j (lambda h)/(mu_0 (1-lambda h)) < pi_j, so the
claimed lower and upper bounds on v hold even at j=h.
Write B=sum v. Since mu*v equals pi through h, all
excess mass B-1 is in the tail. Splitting at v index
3h/4 gives (160.3): above the split use v<=pi/mu_0
and E[2^Bin]=(3/2)^h; below it use the rank tail at
floor(h/4) times B<=1/mu_0. The base (3/2)2^(-3/4)
is strictly below one. Upon division by B the total
deficit on [0,h] and the excess beyond h are both
1-1/B, so this is TV, not twice TV.

Read "on either side" as **on both sides** with
independent uniform changes of basis as in step 1
of the draft. One side alone would leave a subspace
fixed. At ranks j,l with j+l<=h the probability
of either intersection is at most 2^(h+1)/(2^W-1),
by summing over nonzero vectors on each side. Joint
row and column disjointness implies rank j+l by the
two full-rank factors. Conditioning on disjointness
preserves the two-sided action, so the sum is uniform
there. The two intersection events need not be
independent. At live count s in (160.1) the two
independent fair factors fail full rank with combined
probability at most 2^(h+1-W). Conditioned on full
rank the same action proves uniformity. This gives
per tile, before finite coins, a TV bound

    1-1/B + 2^(h+1)/(2^W-1) + 2^(h+1-W).

Indeed couple the counts first; the count tail is
already a mismatch. At zero count no conditioning
exception is needed. The M/W^2 factor retains
2^(-Omega(n^2)). No rank of any input response is
used by the randomization.

## 2. Bounded reductions in the draft

Round a CDF down on the n^2-bit grid, keeping its last
endpoint at one. Summing differences of successive
errors gives TV <=(h+1)2^(-n^2). The advice depends
only on the parameters. The lower bound 1/4 for a
fair square to be invertible follows by exposing
columns, then bounding the product from i=2 onward
by 1-sum_(i>=2) 2^(-i). Four independent bounded
draws suffice per tile, with TV cost <=4(3/4)^(n^3).

For the optional uniform route take a fixed positive
integer c0 (round an exponent up), tau as in Section 2,
and K=ceil(tau^(-3)). An entry has variance at most
1/(4K), hence the bad event costs <=(h+1)tau/4.
Use **unconditional** frequencies among all K trials,
not frequencies renormalized on ranks <=h. For each
of the two truncated inputs a on the good event,

    a_0 - sum_(i>0) |a_i| >= 1-2 lambda-(h+1)tau >= 1/2.

In the truncated algebra the positive-index part is
nilpotent; the finite geometric series has l1 norm
after scaling <=1/(a_0-sum_(i>0)|a_i|). The inverse
difference is a^(-1)(b-a)b^(-1), costing <=4(h+1)tau.
Multiplication by pi has norm <=1. For the clipped
estimate w, clipping contracts distance to v and

    ||w/||w||_1 - v/B||_1
       <= (|B-||w||_1| + ||w-v||_1)/B <= 8(h+1)tau.

Here w is nonzero on the good event. If the count
at zero is m0>0, the jth estimated inverse-convolution
coefficient of pi has denominator dividing
2^h m0^(j+1), by induction in the recurrence with
integer counts. Numerators also have polynomial bit
length even off the good event (each step can grow
the largest absolute value or one by at most 2K).
Use the stipulated default at m0=0. Round the final
CDF as above. One shared estimate with independent
subsequent draws works: add the bad probability once
and the conditional TV errors over tiles. Even separate
estimates fit since M/W^2<=N^2 eventually. The choice
of 10 in tau gives ample room for this specified
joint error. For further polynomial replication
increase the prescribed exponent. This is a family
indexed by precision, as stated.

## 3. Stronger uniform alternative: a recursive acceptance coin

**Proved.** One can draw the added index from nu=v/B
to TV <=(1+2 n^2 h)2^(-n^2) with bounded poly(n)
work for the index alone, without advice or a table
of mu. The two basis changes for making a matrix
still cost poly(N). The following auxiliary procedure
uses only size parameters and its own fresh coins.

Set u_j=mu_0 v_j/pi_j. These are probabilities. The
recurrence we must realize is

    u_j = 1 - sum_(1<=i<=j) (mu_i/mu_0)
                   (pi_(j-i)/pi_j) u_(j-i),      u_0=1.       (F1)

First describe the ideal coin at index j>0.

1. Draw k>=1 with probability 2^(-k), by first head.
   If k>m return 1. Draw k iid uniform addresses in
   the m-square-entry universe. On any repeat return 1.
2. The distinct marks specify a fresh incidence graph
   on their row and column names. Compute i, the binary
   rank of its incidence array after dropping unused
   rows and columns. It is in [1,k]. If i>j return 1.
3. Continue with probability

       a = (2m delta/(1-delta))^k / k! * pi_(j-i)/pi_j.

   If not continuing return 1. Otherwise return the
   **complement** of an independent coin at j-i.

Since i<=k, a<=(2h lambda/(1-delta))^k/k!<=1 for
large n. Use a fixed default outside this range.
Each particular k-set of marked positions is proposed
with probability 2^(-k) k!/m^k. Multiplying by a
leaves

    (delta/(1-delta))^k * pi_(j-i)/pi_j.

The first factor is exactly the mass of that pattern
in the iid law divided by its all-zero mass. Summing
over sets of rank i gives the coefficient in (F1).
Thus by induction the probability of returning zero
is 1-u_j. The ideal procedure terminates at depth
at most h because a nonempty distinct set has
positive rank. No call inspects a supplied matrix.

Propose J~pi by h fair bits and accept iff the coin
at J is one. The joint mass of proposal j and
acceptance is pi_j u_j=mu_0 v_j. The success mass is
mu_0 B>=mu_0>=1/2, and the conditional law is exactly
nu. This also handles j=0, where acceptance is certain.

Use n^2 independent attempts with default zero on
exhaustion. At each recursive step cut the geometric
draw off at n^2 flips, returning 1 on exhaustion,
and round a down to n^2 binary places. The first
cap costs <=2^(-n^2), the two local changes together
cost <=2*2^(-n^2) per step by coupling first deviations.
There are at most n^2 h steps, proving the bound.
Addresses use exactly log2 m bits. The auxiliary
array has at most n^2 rows and columns, and powers,
factorials and binomial ratios have polynomial-bit
representations since delta is dyadic here. This
is a single uniform negligible-error construction,
not a per-exponent estimator. For delta=0 use pi
directly. The sampler does not change honest generation
or settle any subsequent publication task.
