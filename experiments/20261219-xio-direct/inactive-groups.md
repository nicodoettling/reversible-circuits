# Q155. Charge only the active groups, not their chosen symbols

21 December 2026 on 146675c with the experiment delta.
[Contract](plan.md), [group proposals](constructive-resume/group-collisions.md),
[adaptive choices](last-fit.md), [publication center](publication-center.md).
**Author proof of a tighter constructive sufficient condition.**
No new premise. The required activity bound is open for general inputs.

## 1. Conditional model

Use the single-proposal route (G9) with the certain core of (G10),
r=g l, e.g. g=T^2, l=T, r=T^3, k=T^10, trigger rate T^(-5)
as in [group proposals Section 5](constructive-resume/group-collisions.md).
This is a leaf construction, not a change to the goal. The estimates
below are distributional identities before the ordinary change.

Fix all actual keys. A fresh genuine bank w includes the helper
and all proposal tapes. The independent coordinates z_i are
uniform symbols in [l], one per group, chosen independently of w.
Write S for success, c for the literal proposed string, and a for
Pr[S] at these fixed keys. A failed trial emits no successful string.
Conditional on success take B to be a subset of [g] such that

    c is determined by w, B and z_B.                             (155.1)

For the concrete proposal use the groups appearing in (G10).
Here is the deletion argument. In a successful run look at
the chosen price. For every retained equation in its least
optimizer, record each group containing an actual nonzero
error of that equation. No retained equation has a helper
error. There is only one possible erroneous omitted slot in
a recorded group, given by its z_i. Restore tests outside B.
At the selected price or higher the original optimizer is
inside the selected space, so **every** equation earning its
reward remains eligible. Restoring tests can only reduce the
reward of other spaces, leaving the old least optimum the least.
All decisions from the top through the chosen price and the
literal output therefore coincide under the common tie rule.
The certain core is the same. This proves (155.1); the reader
and simulator do not perform these restorations. In particular
if two successful patterns differ only at i and i is absent
from both B's, restoring just that group's test in each gives
one identical instance and hence the same string. This last
neighbor property uses the restoration argument, not (155.1)
on its own.

Put theta=E[|B| | S]/g for a>0. Write H2(x)=-x log x -
(1-x) log(1-x) in natural units with endpoint conventions.
Let d be the average over the uniform designation of the mean
over w of total variation between trial laws for uniform z
and for z conditioned on the designated symbol at its group.
Include the failure atom. Both bounds below hold simultaneously:

    d <= 2 a theta + 2 min(a,1-a),                               (155.2)
    d <= 2 a (theta + sqrt(H2(theta)+log(1/a)/g)).                (155.3)

The first uses the neighbor property. The second requires only
(155.1). There is **no factor log l**, even if l is exponential.
One may also bound d by one. If a=0, d=0 but exhaustion is certain.

## 2. Two proofs

**Neighbors.** Draw z, and pick a uniform group i. Draw a fresh
uniform symbol b independently and replace z_i by b. Conditional
on i,b this couples precisely the two trial laws for that
designation. Each marginal has uniform pattern after averaging b,
also given i,w. The probability of a success at one particular
endpoint with i active is a theta, for either endpoint. Outside
these two events, two successes give the same string. Two
failures coincide too. The probability of exactly one success
is at most 2 min(a,1-a). This proves (155.2). The bound is
especially effective with the complete descending search.

**Information on inactive groups.** Work first at fixed w with
a_w=Pr[S | w]>0. Condition on S, then expose B and z_B. If a
particular pair (B,b) has conditional probability pi, the
relative entropy of the remaining joint law against uniform
independent coordinates is

    log(1/a_w) + log(1/pi) - |B| log l.

Indeed the preconditioning mass of a fixed active assignment
is l^(-|B|), and the rest is uniform on the subset selecting
this certificate and succeeding. The certificate is a fixed
function of w,z. By subadditivity the sum over inactive
coordinates of their individual relative entropies is no
larger. Average over certificates. The entropy of z_B given
B,S,w is <=E[|B| | S,w] log l, **cancelling** the last term.
The remaining bound is

    log(1/a_w) + Ent(B | S,w).

Average w under its success-tilted law, proportional to a_w.
The first term contributes at most log(1/a) by concavity of
x log(1/x). The second contributes at most g H2(theta), by
subadditivity for the membership bits followed by concavity.
No independence after conditioning on success is used.

For one coordinate with posterior probabilities u and uniform
law v write x=u/v. Since (x-1)^2<=2(1+x)(x log x-x+1),
Cauchy-Schwarz gives TV(u,v)<=sqrt(KL(u||v)). This elementary
inequality follows from the second derivative 1/x on either
side of 1, using continuity at zero. Thus after averaging
uniform i and the conditional certificate, the contribution
from inactive i is at most the square root in (155.3).
Active i cost at most theta by the trivial unit bound. Giving
only the successful string instead of the certificate cannot
increase this posterior variation, by (155.1) and convexity.

To see precisely how this compares the trial laws, at fixed w
write p(c) for the *unconditional* successful mass and
p_ib(c) for that mass given z_i=b. Bayes' formula gives

    (1/l) sum_b |p_ib(c)-p(c)|
      = 2 p(c) TV(law(z_i | c,w), uniform).

Sum over successful c and average over i,w. The extra absolute
difference at failure is at most the successful sum. The factor
one half in TV then gives (155.3), with its leading 2a.

## 3. Application and concrete target

Take h independent trials and use the first success. Force the
designated omission in every simulated trial; on exhaustion
use the usual clear Real and dummy Sim. Before moving the
selected masks to fair, couple one trial at a time at fixed
keys and designation. The chance of reaching the j-th trial
with identical histories and no success is at most (1-a)^(j-1).
Use the same bounded generation and ordinary one-sided switch
as (G5), on every trial regardless of earlier decisions. Hence

    beta <= E_keys min(1,(1-a)^h
                   + (1-(1-a)^h) d/a) + h eps_L,               (155.4)

using 1 in the expectation when a=0. Either upper bound on d
may be used before averaging the keys. The ordinary change
is not divided by a. All fields, selection, literal equality,
repair flags, original inputs and the uniform designation are
covered. Nothing in this proof increases the physical price.

For instance in the full descending version h=1,
1-a<=2D/T for every input by (G10)'s price-zero success
argument: each of M columns is hit with probability at most
(r+g) D T^(-5), the outlier cap is M/T, and Markov suffices.
Using (155.2) yields

    beta <= 6D/T + 2 E_keys[a theta] + eps_L.                    (155.5)

A fixed bound E_keys[a theta]<=1/(128 C0) would now suffice
eventually, where C0 is the constant in the four-stream leaf.
In particular **any o(1)** unconditional active fraction suffices,
rather than an extra inverse log of the alphabet. With a price
floor giving only a>=N^(-A) for a fixed A, take h=n^2 N^A;
(155.3) still suffices for theta=o(1) uniformly on those keys,
since n/g tends to zero. Pay separately for exceptional keys.
Do not infer the requisite pointwise success from its mean.

For a proof on a particular instance one may replace B by any
smaller deletion certificate retaining the neighbor property,
or use (155.3) with any encoding (155.1) of *actual outputs*.
A separate option is to measure disagreement of neighboring
outputs directly instead of their certificates. The omission
pattern itself is never published. The general upper bound on
the fraction of active groups for a sufficiently successful
short printer remains unresolved. No change to the conditional
outer dependencies or hypothesis about the printed strings.

## 4. Small checks

At 146675c plus these drafts, Python 3.14.4, standard library,
deterministic from the repository root:

    python3 -B experiments/20261219-xio-direct/check_inactive_groups.py

[Script](check_inactive_groups.py), [counts](inactive-groups-results.json).
All three-valued rules (one failure and two responses) on binary
squares, binary cubes and ternary squares were enumerated. The
test certificate flags coordinates with a successful neighbor
of another color. Check (155.1) before using the information
bound: the neighbor condition alone need not imply (155.1).
On the 24,122 nonempty decodable rules, check (155.2) with
integers and (155.3) to floating tolerance 1e-12. These include
230 rules succeeding on at most one fourth of the patterns.
They are abstract checks at a fixed bank, not a bound on the
target's active fraction or on its cryptographic comparison.
