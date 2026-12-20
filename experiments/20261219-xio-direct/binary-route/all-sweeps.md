# Forward evaluation of the triangular list: formula and gate prices

20 December 2026. [Checkpoint](all-sweeps-checkpoint.md),
[Q123 Section 6](../omit-coordinates.md), [December B](../plan.md).
**Unconditional partial result for this direct evaluation route.**
The formula bound here is not a whole-product bound. This note
concerns a single chosen list evaluated from its original inputs
alone, without auxiliary values supplied from the opposite side.

## 1. Ordinary formula with an explicit saving

On n raw bits x take an ordered computation of m<=n bits

    z_i = Q_i(x,z_1,...,z_(i-1))

and return P(x,z), with all polynomials squarefree binary and of
total degree at most two. The Q123 table construction gives this
model for any initial portion of its chosen output masks. In
particular either orientation of an affine-renamed quadratic sweep
is allowed. There is a bounded fan-in Boolean **formula** with
gates XOR, AND, NOT and ternary mux of size

    poly(n) (19/10)^m.

Here mux is one gate, taking its selector once, not its expansion
as two ANDs and one OR. The construction uses only substitutions
and evaluation of earlier signals, and takes bounded poly(2^n)
work. The expression can be produced with fixed ties.

For m<=2 substitute directly. For larger m write

    P = U + L z_m

where U is quadratic on the raw inputs and the preceding registers
and L is affine on them.

* If L uses a register, let j<m be its last such index. The
  selector L itself is a quadratic readout on j-1 registers by
  substituting Q_j. In arm e of this mux replace z_j by the
  affine expression e+L+z_j (the z_j terms cancel). This expression
  refers only to earlier registers and x. Make this replacement
  throughout the later computation, and use U+e Q_m as the
  readout. Both arms are quadratic readouts on m-2 registers.
  Correctness follows inductively on the actual arm: the substituted
  value is the original z_j, so every later value agrees. The
  other arm too is a total forward computation. Cost: at most
  three subformulas at m-2, plus polynomial overhead.
* If L only uses x, the two candidate readouts U and U+Q_m on
  m-1 registers are selected by a cheap raw test. If either has
  a last coefficient involving another register, apply the first
  rule to that arm immediately. This uses one subformula at m-1
  and three at m-3. It matters that only one arm must qualify.
* Otherwise put a=z_(m-1), a=A, Q_m=B+J a, U=U0+V a.
  Both V and V+J are raw affine forms, so J is too. Instead
  of the two mux arms compute

      U0 + L B + (V + L J) A.

  Now U0,B,A are quadratic on m-2 registers and all multipliers
  involve only raw inputs. Do not substitute the raw multipliers
  into the recursive readouts: that would increase the degree.
  There are three subformulas at m-2.

With c=19/10 the two cost ratios are 3/c^2 and 1/c+3/c^3,
both strictly below one. This absorbs the polynomial expression
management and raw tests at every node. In particular no assumption
on the order, leading degrees or density of quadratic interactions
was used. Constant coefficients, absent terms and the zero readout
are included.

## 2. A more limited actual whole-product consequence

If along the constructed recursion the first rule (the non-raw
selector) occurs at most d times on any path, an ordinary
whole-product five-state reader costs at most

    poly(n) 8^d c^m.

Use the conventions of [the row note Section 5](row-route.md).
Carry a single common double swap as conditional XOR value. A
whole-product word returning this swap when true can be made
conditional on a conjunction of raw tests with polynomial overhead
by guarding its letters. In particular **do not** multiply the
raw-guard overheads at sequential levels. Pass a list of guards
down the tree; at a base leaf print the conjunction once, with
the desired guarded value. All guards on one path are affine tests
or fixed-size combinations thereof and their number is O(n).
At a raw mux use the two arms with complementary extra guards,
and in the last rule distribute the guard to all three terms.
These are XORs with no conversion overhead.

For a non-raw mux use f_0 + s (f_0+f_1), computing all operands
with the inherited guard. The product has the correct guard
since a binary guard squares to itself. For two inputs returning
conditional double swaps, their commutator after relabeling to
(12)(45) and (23)(45) is a conditional triple on 1,2,3. Two
relabeled triples give the desired double swap, since
(123)(124)=(13)(24) with rightmost acting first. Thus this AND
uses four copies of each operand. With the extra f_0 the largest
copy count is five, certainly <=8. This proves the claimed price
by counting copies on paths. All raw expressions and the final
conversion to another desired action have polynomial overhead.
The guards also work after arbitrary affine substitution of raw
bits. The physical implementation uses the same n wires as Q123,
without clean ancillas, for sufficiently many local labels there.

For example d<=m/100 gives a strict exponential saving since
log2(19/10)+3/100<.96. One may apply this direct test per mask
with m=u (dummy updates allowed), in both directions as in Q123
Sections 2-4, taking any fixed 0<lambda<.04 gamma and u=floor(gamma n)
with 0<gamma<1/2. All graph tests and selected masks then have
the required price. The path count is observable by traversing the
constructed formula. This is a sufficient special cost bound, not
an assertion that the number of non-raw selectors is small.

**Remaining gap for this specific route.** For dense computations
the first rule can continue at many levels. Even an implementation
paying one extra selector copy and a single copy of each arm gives
the upper recurrence 4 T(m-2) in that case, with no strict saving.
I do not have a general conversion of the formula bound to the
asked-for whole-product cost on the fixed register. This concerns
the isolated forward-evaluation problem, not a necessity claim about
compilation of sweeps by other routes.
