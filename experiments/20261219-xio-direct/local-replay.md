# Q157. Replay only a few random blocks and skip the missing one

21 December 2026 on 146675c with the direct drafts.
[Q156](paired-validation.md), [Q155](inactive-groups.md),
[original program](constructive-resume/group-collisions.md).
**Constructive conditional proof.** Prefer this criterion to Q156
when the stronger information available at the validator matters.
No assumption on the new procedures. The pass rate is unresolved.

## 1. Independent replays, not simultaneous omissions

Use the same g,l,w,z,c and fixed actual keys as in Q156. Fix any
balanced law on subsets B of [g] of size m, so Pr[i in B]=m/g.
For instance use a uniform block of a fixed equal partition, or
a uniform cyclic start and m consecutive groups. These choices
are exact dyadic draws at the indicated sizes. For any B allow
a list with L entries generated given w, the pattern outside B
and fresh coins. It uses no private information at any omission
**outside B**, but it may use **all** the private data in B.
It is independent of z_B given w and the outside omissions.
Do not pass in the proposal or any part of the issued string
unless it already follows from the allowed information.

Here is a specific algorithm. Propose once as in Q155. For a
validation, replace the omissions within B by new independent
uniform choices and rerun the original deterministic proposal.
Do this L times with replacement, computing the list privately.
There is never more than one omission per group in any proposal.
Thus the zero-price utility guarantee applies to *all* these
replays simultaneously on the same good bank. That guarantee
alone says nothing about agreement.

A trial in Real accepts a valid candidate if q independent
random validations **all** include its literal string. Each
validation draws its own block with replacement and its own
fresh list. The proposal and common bank precede all these
draws. On success release only the original candidate. In Sim
force z_i=t for the designated slot t in group i. Whenever
one of the q blocks contains i, **fail the trial** before
running that validation. Otherwise every list is available.
Use the same h independent trials and bounded fallback rules
as Q156, including fresh fair responses at t throughout Sim.

## 2. A comparison relative to actual success

Write x=x(w,z) for the conditional probability of a validation
hit (zero for an invalid candidate). Let S be single-trial
success and a=E x^q at the given keys. In the genuine comparison
before the ordinary change let d be the averaged trial variation,
including abstention as usual. For a>0,

    d/a <= 2 (1-a^(1/q) + sqrt(log(2 L/a)/m)) + q m/g.          (157.1)

In particular **the cost of skipping is relative to success**.
An additive comparison by the chance q m/g of visiting the
target would not be enough at arbitrary inverse polynomial a.

First consider the proof-only issuer that forces the designation
but can perform all validations, even in its block. Under Real
conditioned on S the mean chance of a *fresh* hit is

    E[x | S] = E[x^(q+1)]/a >= a^(1/q)

by convexity applied to x^q. Equivalently the mean probability
of S without a fresh hit is <=a(1-a^(1/q)).

Fix a block B and make one fresh list there. Let E_B denote S
and a hit on this fresh list and u_B its probability. Condition
on E_B for positive u_B. Relative entropy of the full conditional
law against the base law is log(1/u_B). In the base law z_B
is independent uniform given D=(w,z_outside,fresh list coins).
Hence under E_B the expected deficit of the joint entropy of
z_B given D from m log l is <=log(1/u_B), by projecting the
relative entropy and using the chain rule. Revealing c as well
costs at most log L because c is in this list. Thus

    sum_{i in B} E KL(law(z_i | D,c,E_B) || uniform)
        <= log(L/u_B).

Use conditional entropy subadditivity here. Forgetting everything
except w,c on E_B and applying the elementary TV inequality
of Q155 gives mean posterior variation <=sqrt(log(L/u_B)/m).
The unnormalized contribution is at most a sqrt(log(2L/a)/m)
by monotonicity of u sqrt(log(2L/u)) on (0,1]. Charge the
full a-u_B on S without a fresh hit. Average over fresh blocks;
a uniform group in a balanced block is uniform overall.
The posterior-to-trial calculation of Q155 Section 2 now yields
the first term of (157.1), including its factor two.

For the skip charge, average over the uniform designation.
In the intermediate forced law this is exactly an ordinary
draw of w,z and the q validations, followed by a uniform group
i independent of **all** those variables and designation of
its symbol z_i. Indeed before conditioning on S, z_i has the
correct uniform marginal; at fixed i,z_i every other symbol
has the unforced law. Changing the output to failure on a
visited designation can cost only on S. On every successful
tape at most q m groups have been visited. Thus the mean cost
is <=a q m/g even if the successful blocks are selected in a
highly nonuniform way. This proves (157.1). Tapes that already
fail do not incur the skip charge.

The actual restricted algorithm now uses no hidden data at t.
Use (155.4) with (157.1) and the original ordinary comparison
on the masked response at t per trial. Apply the whole bounded
algorithm, including its validation and skip decisions, on both
branches. No conditioned ordinary challenge, change of a premise,
or loss proportional to L or q in the number of ordinary inputs
is needed. Count the greater computation in the test sizes.
For a=0 charge unit exhaustion. Exact Real validity is checked
even on trials with a very small success probability.

## 3. Quantitative target

Take m the first power of two >= n^2, q=n^2, and L any fixed
polynomial in N. If a>=N^(-A) at the given keys, (157.1)
is O(1/sqrt(n)) since g=T^2 is exponential in n. Choose
h=ceil(n^2 N^A). This gives both vanishing charges at those
keys, as in Q156. A probability <=1/(64 C0) of exceptional
keys suffices eventually for the same constant leaf goal.
No replay list or number of retries enters the literal length.

For the concrete replays, let

    p_B(w,z) = Pr_b[c(w,z_outside,b)=c(w,z)],

for a valid c(w,z), where b is fresh uniform on B. Thus
x=E_B[1-(1-p_B)^L]. A sufficient target is that at each
good input with probability >=N^(-A0) over the bank and
proposal, it is valid and **at most 1/n of the blocks**
have p_B<N^(-A1), for fixed A0,A1. With L=ceil(n^2 N^A1)
we have x>=(1-1/n)(1-exp(-n^2)) on this event. Therefore
a>=N^(-A0) exp(-3n) eventually. This is only an existence
calculation on the honest proposal distribution; no frequency
or list of all possible patterns has to be computed.

For a concrete distinction from whole-pattern collisions,
consider an abstract publication of the parities of disjoint
chunks of g coordinates, one bit per chunk (use the low bit
of each symbol at l even). Take chunks of size m and a
uniform cyclic validation block. Every symbol matters but at
most two parity bits can change in a replay, so p_B>=1/4
everywhere. Two full independent patterns collide with
probability 2^(-g/m). The chunk law itself is not a solution
of the leaf. At the opposite boundary if c gives the entire
pattern, p_B=l^(-m), which gives no such estimate. This
criterion is not a universal bound on arbitrary issuers.

**Open.** Construct a sufficiently stable short program for
the actual keys. A promising way to use (157.1) is to ask
for short lists across one block while allowing unrelated
choices on all other blocks. Do not equate exact utility at
zero price with this property. The unchanged conditional
outer dependencies and comparison B contract are those of
Q155 and the [plan](plan.md).

## 4. Small checks

On 146675c with the experiment delta, standard library,
Python 3.14.4, no randomness, from the repository root:

    python3 -B experiments/20261219-xio-direct/check_local_replay.py

[Script](check_local_replay.py), [counts](local-replay-results.json).
On binary alphabets with failure and two possible literal
items, the Q156 variant uses the coordinatewise minima in
a pair as an orientation-free singleton list, two retries
and all blocks required. The Q157 variant uses two cyclic
blocks drawn independently with replacement and two fresh
replays per visit. There are 6,640 and 13,120 nonempty
rule/parameter combinations respectively; the second includes
2,484 with success <=1/4. The check compares the actual
averaged trial variation including failures to the formulas,
which are loose at these sizes. It checks the skip charge
by integer counts, the fresh-hit inequality to tolerance
1e-12, and the chunks example separately at g=128,m=8.
The latter has full collision probability 1/65536 but
1/2 or 1/4 on the 128 cyclic blocks. These are abstract
omissions, not measurements on a primitive or estimates
of asymptotic pass rates.
