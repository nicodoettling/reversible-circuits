# Q178 independent audit: columns, finite shifts and reader cost

21 December 2026 on 146675c with the direct drafts.
[Q178](../span-noise.md), [tracks](
../constructive-resume/tracks.md) Sections 1-2, [Q167](
../direct-cross.md), [integer totals](q163-audit.md)
Section 3, [contract](../plan.md). **Verdict: no blocking
error in the forward linear algebra, bounded sampling or
stated conditional scalar cost.** The missing span bound
is substantive. No assertion about an ordinary quantitative
premise or the later compiler transfers. This is a paper
check; no tests or parameter assessments.

## 1. Public finite law

Write r=rank_Q(Y), I for independent columns, F for their
complement, A=Y[B,I] nonsingular, J=Y[:,I] A^(-1), and
Delta=|det A|. In particular J[B,:]=I_r. For each column
its restrictions to B determine the column (the restriction
map is injective on the column space), proving
Y=J Y[B,:]. A row exchange with coefficient of magnitude
>2 more than doubles Delta, never affecting the selected
columns. At most log2(r! max(1,H)^r) such exchanges are
possible. Recompute from the original entries; the bounds
on all minors and the adjugate control bit length including
in intermediate pivot comparisons. Delta J is integral
irrespective of the sign of det A.

The congruence in (178.3) is exactly the kernel of Delta J
modulo Delta. If the columns of G0 generate the current
solution subgroup, imposing the next row a on G0 x
is precisely the equation (a G0)x=0. The carried
unimodular change of generators reduces that one row
to its gcd and zeros over the integers. Thus a diagonal
factor Delta/gcd(Delta,g) on the first new generator is
necessary and sufficient. No freeness over a composite
modulus or uniqueness of coefficients is needed. A
two-coordinate Bezout update maintains the partial gcd
and a zero, with the remaining coordinates unchanged.
Reducing the generator columns after each such update
is valid since the equality needed is only modulo Delta.
The row for the next update can use the running integer
gcd and the untouched representatives. Size is polynomial
in the bit length of Delta, not Delta itself.

An alternative avoiding the unimodular bookkeeping is
to keep k generators d_i, initially the r unit columns.
Put u_i=a d_i mod Delta and g=gcd(Delta,u_1,...,u_k).
Find d in their span with a d=g mod Delta by extended
gcd. Replace the list by

    d_i-(u_i/g)d    for 1<=i<=k,       (Delta/g)d.

These are killed by a; for a surviving sum of old
generators the coefficient lost on d is divisible
by Delta/g, so they span exactly the survivors.
This costs at most r+M generators, each reduced after
the update. If used, adjust the uniform-draw count
in the precision schedule accordingly. Q178's own
constant generator count needs no such adjustment.

## 2. Coupling and all-tape bounds

For integral e in the real image with Yv=e+q c,
necessarily c=J c_B, so c_B reduces to an element
of (178.3). The three shifts on t,b,d therefore
map the two uniform group laws to themselves, and
cost at most sum_i min(1,|e_Bi|/X) on the box by
coordinate coupling. Before reduction the change
of the numerator of x_I is

    e_B+q c_B-Y[B,F]v_F=A v_I.

Changes due to taking representatives for b and d
lie in q Delta Z^r. Since Delta A^(-1) is integral
they change x_I only by multiples of q. The floor
change modulo q is consequently exactly v_I, also
at negative integers and rounding boundaries. This
is a coupling of **coefficient vectors**, not merely
of their evaluations. On each actual tape the image
before rounding is Jt+qJb and Jb is integral; after
flooring, the lift bound is 2r X/2 + rH. These are
integer lifts: subtract the integer qJb and the
integer changes due to coefficient reduction from
the actual integral output. No distributional
assumption is needed for this estimate.

There are 2r+|F|=w+r<=2w scalar draws, including
the r uniform generator coefficients. Modulo bias
is at most m/2^p per draw for range m. Hence zeta
suffices at each end. The case Delta=1 has trivial
group, rank zero needs just the w uniforms modulo q,
and q=1 has only one output. The example Y=(2,0)^tr
really needs the extra shift when q is even: J is
the first unit column, and b=0,1 changes x_I by
q/2 while keeping its output modulo q after applying
Y. The other boundary example is outside the entry
budget as stated.

**Encoding qualification.** For a bit complexity
claim with precision cost log(1/zeta), take as input
the requested exponent ceil(log2(1/zeta)), or charge
the length of the supplied dyadic as well. An arbitrary
dyadic near 1/2 can have a much longer denominator.
Rounding down to the next dyadic power only improves
the bound. The actual choice 2^(-n^2) is unambiguous.
All other numbers in the sampler have polynomial bit
length in the stated input sizes. No loop over residues
or over the group is used.

## 3. Application and accounting

Digit r of each raw track entry has integral coefficient
2^r times its key coordinate reduced mod q. The digit
sum therefore has exactly the required modular value;
the signed errors themselves are not digitized. With
two genuine tracks the common q/2 times the bit function
cancels on **all** rows. Representatives of h_1-h_0
can change c but not e. The real-span condition therefore
gives (178.2) with r<=w, ||e||<=2^(2 n^2+1). The fair
permutation of the two assigned descriptions couples
the active positions uniformly. Installation and erasure
use only public processing of the array being changed
and the independent other key. The public auxiliary
coins must have the same law at both ends of this
change. With exactly those dependencies I get (178.8):
two whole-array Ebox costs, one p_bad, one bound on
the coefficient shift, and 2 zeta. No charge per
address. This is only the conditional implication.

The box conversion of tracks (1) at the larger
modulus still reduces to the requested power-of-two
divisor q with the odd ell convention. The argument
uses divisibility and the larger sample count, not
the lower inequality Q^6<=T<64 Q^6 with the
*old* floor convention. The evaluation error bound
uses d1 log(m0+1)=o(n), so 2^(2 n^2) is conservative.
Since ell=Theta(n^4), X=2^floor(ell/2), the sum
2^(2 n^2)+w(X+H) is <q/8 eventually, even for
arbitrary dummy arrays. Likewise the explicit
w 2^(2 n^2+1)/X and 2 zeta are negligible in N.

For each fixed path the integer matrix product of
public bits has entries <=m0^d1. Its binary length
is O(1+d1 log m0). A balanced product takes
O(log(d1+2) log n) extra fan-in-two depth with
polynomial-bit intermediate arithmetic. Repeated
uses are counted as occurrences, at most 2^d1;
NOT only changes the sign, and the multiplication
order in (178.9) is leaf to root. The number of
base digit columns is 2(d0+1)ell, and multiplying
the optional 2^(h/9) list size by m0 fits inside
2^floor(h/8) with the base digits eventually.

The O(log n) arithmetic depth for modulation and
comparison is for a **single** product and terminal
work, not an unrestricted w-input sum. Signed
column bits can be put in canonical form by
polynomial-bit negation and selection. Truncate
each product before the integer-total procedure.
Keep ell+ceil(log2(w+1))+1 places in that total.
The equal-stamp schedule of Q167 retires only
O(log(w+1)) integers and costs w^(23/5) copies
per retired bit, inclusive of all summands.
Their final carry arithmetic needs just poly(n)
copies. Thus the literal exponent is

    (23/5)(h/8)+h/4 = 33 h/40,
    7h/8-33h/40=h/20.

This absorbs o(n), polynomial factors and floors
uniformly for h>=n/4. The generation-only Y tables
and linear algebra are poly(N); the additional bits
must actually be supplied as small programs, not
merely be computable by an offline table algorithm.
The first unproved step is still the uniform
public construction for (178.7), followed by the
separately stated dependencies for comparison B.
