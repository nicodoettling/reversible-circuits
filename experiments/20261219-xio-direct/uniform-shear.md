# Q184. A uniform-input task on involutions

21 December, direct drafts on 146675c. **Author reduction;
no general weak compiler yet.** [December B](plan.md),
[Q135](flat-vote.md), [Q134](component-probes.md),
[Q130](formula-products.md). A separate route from Q183.
No assumption is introduced. In particular there is a concrete
short **input** word for the intermediate permutation. We do
not infer that a short formula can be found from this.

## 1. Sufficient task: ordinary uniform agreement

Fix rational 0<beta<=1/64. With Q135 write

    r=floor(beta n), J=2^r, k=floor(n/2)-2r,
    d=floor(r/4096), rho=2^(-d), L=2^(k-3r), H=2^(2r).

Use positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost first), N=2^n. Consider an input word U of length
<=H promised to implement a shear

    (x,t) -> (x,t + h(x)),                                      (184.1)

where t has a bits and addition is XOR. Unused controls and
output wires are allowed. The procedure sees the word and may
compute the entire table. It gives one Boolean formula per t bit,
of **total** size <=L-a-1 over the n input bits in the convention
of Q130, or a blank. Its work is bounded poly(N). Two options:

* a=1. The expected absolute signed correlation of the formula
  with the **actual last output bit** on a uniform n-bit input
  is >=2 rho. Blank scores zero.
* a=2d. The expected uniform fraction of addresses on which the
  proposed a-bit vector is **exactly** the actual t output is
  >=2^(-a)+2 rho. There is no requirement on any other output,
  or on the distribution of wrong answers. Blank scores zero.

Either option suffices. Require negligible-in-N comparison of
the **entire formula list or blank** for equivalent inputs,
including unequal lengths, against nonuniform poly(N) tests
given both words. A table-only algorithm has zero gap.
The uniform input for scoring is independent of the algorithm.
No marked set, rival, inverse-direction output, simultaneous
guarantee on individual points or per-coin guarantee is needed.
In the second option agreement 2^(-2d)+2^(1-d) is enough
even though it tends to zero. Constants above leave slack.

**Transfer.** A procedure in either option gives B for every
fixed polynomial original source bound, with exact n-wire
permutation on every tape, bounded poly(N) generation, eventual
length 2^floor((1-beta/1024)n) and negligible-in-N comparison
on complete words given both spellings and poly(N) fresh calls.
The intermediate input bound H is exponential in n, with
arbitrarily small fixed positive exponent, **not polynomial
in n**. Only the explicit inputs below are needed. In fact
averaging the success requirement over their construction for
each fixed original source suffices, retaining comparison.
No claim of a converse for this particular formula budget.

## 2. Embed a random restriction in a genuine short word

Let R be the supplied original word (allow also the three extra
gates of Q135), f its first output bit. Put c=max(3,a).
Use registers

    (u,i,v,tau) of lengths (k-r, r, n-k-c, c),

with the last a bits of tau designated t; its other bits are
idle. Draw a uniform affine bijection A of n bits and independent
uniform binary masks M_1,...,M_a of length J. Index each mask
by r-bit strings. For each i,v put

    F_(i,v)(u,j) = A(u,i+j,v,0^c).
    h_b(u,i,v) = XOR_j M_b[j] f(F_(i,v)(u,j)).                   (184.2)

Only u,i,v enter the shifts. Use exactly (184.1), with the
remaining c-a wires included in x and unchanged. In particular
this squares to identity (the zero shift is allowed) and does
not rely on knowing that any input bit starts at zero.

For every fixed j, the map (u,i,v) -> A(u,i+j,v,0^c)
is an affine **injection** on all the context wires. This is
why i occurs in (184.2). By Q134 a conditional triple on tau
controlled by this output bit of R costs 2^o(n) gates including
affine changes, for every fixed polynomial source bound.
A flip of one specified bit on c wires is even (2^(c-1) swaps).
Pair its swaps, write each pair as two triples and condition
all those triples on the required bit. Thus one may flip t_b
on *every* setting of tau without any clean wire. Do this for
each selected j and b. The shifts commute since their sources
ignore tau; the literal length including repetitions is

    <= a J 2^c 2^o(n) <= H

eventually, as c<=2r/4096+3. This is a bounded poly(N) map on
spellings. Two equivalent original inputs give equivalent U
for common A and masks, even if the internal triples have
different implementations. All gates of U are counted. The
word is an **input** to the procedure, never a free oracle in
the final circuit.

## 3. Pull one random mask back out

Draw b uniformly among the nonzero a-bit vectors, independently
of (184.2) and the response. In the first option b=1. Draw
independent uniform i,v,tau; these will be used to specialize
the formulas. For a response Q, take the following formula in u:

    b dot Q(u,i,v,tau) + b dot t.                               (184.3)

A blank stays blank. This uses each tree at most once,
at most a-1 new binary XOR nodes and at most one final NOT.
Constants replace input literals. The size is <=L. Its desired label is

    XOR_j M[j] f(F_(i,v)(u,j)),   M = XOR_{s:b_s=1} M_s.         (184.4)

For a=1 the expected absolute signed correlation over u is at
least the original one: specialize the other bits at random and
use the triangle inequality. For a=2d let e be the difference
between predicted and actual t outputs at an address. Exactly

    E_{b != 0} (-1)^(b dot e)
           = (2^a [e=0] - 1)/(2^a-1).                           (184.5)

This follows by pairing terms on any nonzero e before deleting
the zero character. For blanks use zero correlation. Consequently
the expected absolute signed correlation in u is at least the
expected signed one, which is at least 2 rho by Section 1.
This computation neither estimates the most useful parity nor
prints a separate table of auxiliary answers.

The marginal question (F_(i,v),M) is exactly Q135's law by
affine symmetry and the nonzero choice of b. Conversely, given
a Q135 question (F,M), first draw b,i,v,tau independently as
above. Extend F to A uniformly subject to (184.2): match the
k linear columns, complete to a uniform basis, and fix the
translation from the image of the specified offset. Draw all
but one M_s independently and fix the last participating one
to give (184.4). This samples the correct **conditional** law.
The procedure only receives U, not the distinguished vector
or specialization. Thus the same averaging applies in the
required question-first experiment.

## 4. Comparison, cost and limitation

For comparison in Q135, fix the two original spellings, the
given question and the random choices producing the two U.
These are equivalent legal inputs. A distinguisher can hardwire
the two original inputs and the sampled context as polynomial
advice, specializing the formulas itself. Average the uniform
negligible bound over these choices. Equivalently a failure
of this bound on the joint data would fix choices and give
such a test on the two U. No averaging of a comparison over
only successful addresses is used.

For bounded generation sample extensions by independent columns
outside the preceding span and nonzero b by rejection. Use n^2
attempts per choice with success probability at least 1/2, and
blank on exhaustion. The statistical change is negligible, so
the >=rho requirement survives. Apply [Q135 Sections 2-5](
flat-vote.md) to (184.3), which is an ordinary formula ignoring
the extra inputs. This includes inverse sources, full literal
printing via Q130, deterministic table corrections, verification
and fallback, and Q135's same finite conventions including the
one-wire parity exception. Its polynomially many call hybrids
already include both original inputs; repeat them for poly(N)
fresh words. There is no variable length output from this step.

Why formulas? The specialization in (184.3) fixes all the
additional input bits while leaving the circuit free to be
evaluated at *any* setting of Q135's ignored bits. This is free
up to the stated XOR overhead for trees. Simply imposing fixed
input bits on an arbitrary reversible word would not give a
literal permutation with this property. Q134 does not in general
broadcast one pinned computation across exponentially many
additional settings at the same price. In Section 2 only c
wires are pinned and we paid the full 2^c factor.

**First open step.** Construct either approximate formula
procedure for the actual shears from Section 2. A table-only
method could fit each shear directly. With spelling access one
must prove comparison of the formula lists themselves. The
short witness from Section 2 does not by itself give a short
formula or a discovery algorithm.

## 5. Arithmetic checks

From the repository root at 146675c with the direct drafts,
Python 3.14.4, standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_uniform_shear.py
```

[Finite record](uniform-shear-results.json). The affine-law
check uses four ambient dimensions for the extension counts
alone. It counts 96 extensions at each of 13,440 restrictions
including the specialization bits. Separately, c=3 through 7
tests the two-triples implementation at all settings of the
controlled flip. The remaining checks are (184.5) up to eight
bits and the mask law up to four masks of three bits each.
These are not checks of asymptotic coverage or security.
