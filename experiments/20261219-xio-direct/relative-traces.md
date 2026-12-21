# Q210. Recover the common gates from differences on unrelated input pairs

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q209](anchor-checksum.md), [role 1](discovery-resume/gauge-rows-checkpoint.md).
**Unconditional decoder and exact accounting. Conditional transfer;
no general response bound.** No new computational assumption.

Use Q209's schedule of m mandatory Toffolis, n>=4, N=2^n,
h>=1 the fixed polynomial source bound. Set the origin to 0.
The public input is the full table of P; the searched word b
has m pairs of bits implementing d -> P(d)+P(0) by (209.3).
All additions on bits are XOR. Read gates in execution order;
print with rightmost acting first.

## 1. No common pivot needed

At slot i write the two read wires as a,c and the target as j.
For state s the change to wire j is

    L_i(s;u,v) = s_a s_c + u s_c + v s_a.

For any ordered pair e=(x,y) of initial addresses, the requested
m-bit string w_b(e) is the XOR of the two sequences of **changes**
at the m target wires. It does not specify either individual
trajectory. Its prefix gives the current difference r between the
states, starting at x+y and toggling coordinate j by w_i at slot i.
Its last difference must equal P(x)+P(y).

Given a list of pairs and one proposed string per pair, go forward.
On a branch with the earlier common letters already fixed, compute
the current state s of x for each pair. Require the two current
letter bits u,v to solve all the simultaneous linear equations

    r_c u + r_a v = w_i + r_a r_c + s_a r_c + s_c r_a.         (210.1)

This follows by adding L_i(s) and L_i(s+r). If inconsistent discard.
Otherwise choose uniformly among the solutions and advance s and r.
At the end check the whole table, not just the pairs. The **matrix**
at each step depends only on the proposed strings and the addresses.
Only the right side needs the earlier choices. Therefore, for the
actual strings of any one b, the probability of choosing b is exactly

    2^(-D),   D = sum_i (2 - rank_i).                            (210.2)

No assumption is made about success on other branches. In particular
the method can tolerate O(n) free bits. All choices need at most two
fair bits. Neither a shared endpoint of the pairs nor translation
of their equations to a common pivot by joining paths is needed.

For a fixed b and independent uniform x,y, the current states are
independent uniform by prefix bijectivity. Each nonzero functional
of the two reads takes different values on them with probability
1/2. For r independent pairs every rank is two except with probability
<=3m 2^(-r). No independence between slots is needed. This observation
alone does NOT supply a single response w.

## 2. Turning weak signed answers into candidate probabilities

Fix a polynomial-time table-only rule for choosing a pair e and
a rational array g_e(t,a) in [-1,1]. It can use the entire table.
Use a binary field of size q=poly(N), t,a in that field, and set

    F_w(t) = sum_(i=1 to m) w_i t^(i-1),
    C_w(t,a) = (-1)^<a,F_w(t)>,
    c_e(w) = E_(t,a) g_e(t,a) C_w(t,a).

The inner product is binary in the public field basis. For instance
use a product of responses at x and y. **Any** unknown common sign
depending on both t and a in the two individual responses cancels.
Do not require the separate signed answers to have any correlation
after averaging over these masks. A query on a hypothetical b costs
two point tracks and one running parity, not two unknown traces.

Fix a rational threshold theta in (0,1] inverse polynomial in N and
q>=128 m/theta^2. All data have effective polynomial bit lengths.
Use Q209 Sections 4-5 with l=m, B=1, rho=theta and absolute Fourier
scores. Its proof works for every such q. Keep only distinct returned
binary strings with |c_e(w)|>=theta. Every such w is found by (209.7).
The size and, more usefully, the *mass* of the list obey

    sum_{kept w} c_e(w)^2 <= 2.                                 (210.3)

Indeed different normalized sign vectors C_w have pairwise inner
products in [0,(m-1)/q] by orthogonality in a and the root bound in t.
For L kept vectors their Gram matrix has norm <=1+(L-1)(m-1)/q
by absolute row sums. The vector g_e has squared norm <=1 in the
same normalized inner product. Thus L theta^2 <= sum c^2 <=
1+L theta^2/128, proving (210.3). The actual list may therefore
be much shorter than the interpolation degree.

Give each kept string probability c_e(w)^2/2, using failure for
the excess space. To make the draw bounded, round down individually
to multiples of 2^(-k), with k least such that 2^(-k)<=theta^2/4.
Call the resulting mass p_e(w). It is >= c_e(w)^2/4 on the list.
The truncation is exact arithmetic, not an uncharged sampling error.
One can also use direct string lists or any other bounded sampler
of relative traces in the next calculation.

## 3. Exact success formula; enough signal on the right pairs

Condition on the public bank and its initial coins. Let mu be the
actual distribution of a pair, and p_e the actual proposed-string
probabilities (including any additional coins at this draw).
Perform r independent draws, then apply (210.1). For each exact b set

    W_b = E_(e under mu) p_e(w_b(e)),
    nu_b(e) = mu(e) p_e(w_b(e)) / W_b.

Drop terms with W_b=0. For r>=1 the success probability is **exactly**

    sum_{exact b} W_b^r E_(nu_b^r) 2^(-D).                       (210.4)

If the algorithm outputs b, the proposed strings must be b's actual
differences by induction in (210.1). Conversely for those strings
(210.2) applies, including if others are also possible. Multiply and
sum over the disjoint chosen b. No computation of the solution set,
nu_b, W_b or D on unseen branches is called for. Different pairs may
have different proposal rules in different rounds: use the product
of their W's and the corresponding product law instead.

For a concrete sufficient bound put delta_(i,z) equal to the nu_b
probability that row (r_c,r_a) at i has dot product one with z,
for each nonzero two-bit z. Here the r in the row denotes the current
difference, not the sample size. A rank deficit d has 2^d-1>=d
nonzero null vectors. Hence by linearity and convexity,

    E D <= A_b(r) = sum_(i,z) (1-delta_(i,z))^r,
    success >= sum_{exact b} W_b^r 2^(-A_b(r)).                  (210.5)

For example it suffices to have a single b with

    r log2(1/W_b) + A_b(r) = O(n).                              (210.6)

One useful regime is r=O(log(2m)), with large enough constant,
W_b >= 2^(-O(n/log(2m))) and all but O(n) of the 3m deltas
bounded below by a fixed positive constant. Another is r=O(n)
and constant W_b, permitting deltas as small as a sufficiently
large constant times log(2m)/n. One may simply try every r up
to a public polynomial cap. Different proposals per round replace
the powers in A by products. A collection of b's can suffice even
if no one of them passes (210.6). In applying (210.5) do not
substitute uniform x,y for nu_b without a reason.

A useful invariant formulation with real answer quality but no
rounded masses: put J(e)=c_e(w_b(e))^2 and J=E_mu J(e). If J is
at least 2^(-O(n/log(2m))) and for all but O(n) tests (i,z)

    E_mu J(e) [row_i(e) dot z = 1] >= eta J                     (210.7)

for constant eta>0, take theta^2<=eta J/2. Then W_b>=J/8 and
each indicated delta is >=eta/4: the excluded total is at most
theta^2, retained weights lie between J(e)/4 and J(e)/2.
Use a public lower bound on J for the choice of parameters;
the inequalities must hold for the resulting q. In particular
one need not predict signs consistently across different pairs.

## 4. A public response construction and its exact sufficient test

For each (t,a), choose any rational function f_(t,a)(x) in [-1,1]
of P and x. Use g_(x,y)(t,a)=f_(t,a)(x) f_(t,a)(y) and uniform
independent ordered x,y. Let h_x be the length-m change string
for x under b. Put H_(t,a)(x)=f_(t,a)(x) C_(h_x)(t,a).
Then c_(x,y)(w_b(x,y))=E_(t,a) H_(t,a)(x) H_(t,a)(y).
For a test (i,z) write l(x)=(-1) to the power given by z dotted
with the swapped pair of reads before i. This is a balanced sign.
Define

    B(l)= E_(t,a),(s,d) (E_x l(x) H_(t,a)(x) H_(s,d)(x))^2.

The two mask pairs in this expression are independent. Expanding
the square gives **J=B(1)** and the left side of (210.7) equals
**(B(1)-B(l))/2**. In particular it is a second moment of products,
not a requirement that f be oriented on the address set. Correlation
confined to a cluster of inputs can give positive J but zero across
a necessary cut. The subtraction is necessary in this test.

An explicit bank to investigate: at each x sum C_(h_x)(t,a)
over the four-letter programs ending correctly at x, optionally
restricted to a cost level of Q209 and weighted by a fixed power
of the number of matches with P(d)+P(0) on other inputs d. Take
the sign of that sum, zero on ties. Use the same restriction and
power for all x. These are bounded integer computations by
contracting the current-state matrices once per slot, multiplying
the local sign when x's target bit changes. For a fixed power
the extra point tracks have polynomial total cost. No label w
or true b is an input to the bank. One can also supply two-point
answers directly to Section 2; they need not factor.

**First open step.** Find actual table-derived responses with the
joint mass and coverage in (210.4) for all promised P. No bound of
this kind for the proposed bank is established. The identities
above are for synthesizing the common description, not a new
security premise. A bank concentrating on different words at
different inputs may have little joint mass.

## 5. Transfer

If the average of (210.4), including initial coins, is at least
N^(-C) for a fixed known C, run ceil(n^2 N^C) independent trials.
The Q209 Section 6 verification and padding now apply verbatim:
translate by P(0) after the D product, check the full table and
use the indicated fixed length Theta(sqrt(N)) including padding.
Every tape is exact, with the original padded word only on
exhaustion. Exhaustion probability <=exp(-n^2) controls the
entire-word gap under common coins, also given both spellings of
possibly different lengths and for polynomially many fresh calls
by the union bound. Costs are bounded polynomial in N and the
public source bound for polynomially bounded parameters. Q209's
finite conventions apply below n=4. This is conditional on
algorithmic coverage; it is not unrestricted comparison B.

## 6. Reproduction

[Script](check_relative_traces.py), [results](relative-traces-results.json).
From 146675c with direct drafts, Python 3.14.4, standard library,
deterministic, run at repository root:

    python3 -B experiments/20261219-xio-direct/check_relative_traces.py

On four wires use targets 2,3,2 and respective controls (0,1),
(1,2),(0,1). There are 64 choices and two give the selected
table. Use six possible ordered pairs, two draws, and directly
propose changes by endpoint-conditioned counts with an extra
abstention weight one. This rational toy law is evaluated exactly,
not sampled. For all 100 nonabstaining ordered combinations the
surviving branches and their individual probabilities match word
enumeration and (210.2). Twelve have disjoint endpoints, full
ranks and a valid final word. The total success probability
32194177/239320900 also matches (210.4).

Separately compute the endpoint-only sign votes of Section 4 on
one of the two correct words as reference using all 4096 field
and mask pairs over GF(64). Evaluate J and all nine crossings in
two ways, by address pairs and by mask pairs. They agree, with
J=45833/131072 and least crossing fraction 16900/45833. The
field is for these identities only, not the conservative
asymptotic interpolation parameters. Nothing in either test
demonstrates that the required joint mass persists at scale.
