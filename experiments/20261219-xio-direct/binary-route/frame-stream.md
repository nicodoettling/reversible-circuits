# Five plain streams suffice, independent of the scalar formula

20 December 2026. **Keep, conditional reduction; initial publisher
still open.** [Checkpoint](frame-stream-checkpoint.md), [December B](../plan.md).
This is for the unrestricted shallow scalar input of [Q48](../xor-translation.md),
not a condition on an endpoint. The only generator needed here is
the ordinary independent Boolean generator of Q9 Section 2. Keep the
separate array and outer inputs as before.

## 1. New leaf and rates

Use N=2^n, n/4<=h<=n-3, b=ceil(h/2), I=2^(h-b), J=2^b,
k=2^floor(b/2). Take M the next power of two at least J n^2.
Write R for the fixed ordinary generator from k bits to M bits
with gap eta, and d0>=1 for a constant bound on its binary degree.
Only the old amplification needs a degree bound. All sums below
are XOR; products of tables are entrywise. Use the fixed stream

    H(x,y,p,q,r) = R(x) R(y) + R(p) + R(q) + R(r).                (1)

In the missing comparison the five keys are independent uniform
k-bit seeds, as are the other five keys. Every address has the
**same** outer predicate. No schedule of private lookups, formula
coins, gate types, address masks or query matrices enters (1).
This works for the prescribed R itself, without requiring special
seed values, any joint guarantee on related inputs, or recognition
of a special generator family.

Set d=2d0, B=2^(2d+1)-1, P=4B+3, L odd with
exp(-L/8)<=1/(4P), C=64 L (P+1)^2. Either target suffices:

1. [Paired columns](public.md) Section 1 with G=H. Given W and
   the five seeds s at mode zero, at each address ordinary error
   <=1/(8P) for independent uniform W,s. At W=H(s)+H(t)
   compare (s,0) and (t,1) complete publications given s,t,W
   for independent uniform s,t, gap <=1/(16C) eventually at
   each enlarged nonuniform poly(N) size.
2. [Q66](../average-issuer.md) with **this H**: the target is
   A H(s)+R'(u), one further independent ordinary pad as there.
   Use exactly (66.1)-(66.2), with these P,C; thus inverse
   polynomial or constant random-address sign gain delta and
   gap a sufficiently small constant times delta suffice.

Both use bounded poly(N) issuance and total packed control cost
M^(1-gamma) 2^o(n), fixed gamma>0, as in paired columns Section 6.
The first target gives any scalar saving below gamma/2; the second
gives any below min(alpha,gamma)/2 for Q66's packet parameter alpha.
As a concrete rate comparison, if each R bit has degree d0 then
expanding Q9's raw cubic terms directly gives a safe 3d0 bound
for Q53 (private input leaves use only a linear selector times
one raw coin). Here **2d0** suffices, with no garbling term in
any bottom key. This is a sufficient bound, not an optimality claim.

Indeed apply paired columns Sections 1-4 with v=(x,y) and
A(v)=R(x)R(y). Its proof uses the degree bound on A and R,
three independent additive pads and the ordinary gap eta via
one pad. It provides fixed-input amplified issuance, including
comparison for fixed equal parent tables and fixed public W.
Q66 Sections 2-5 before their final Q53 invocation need only
the parent key law, identical target after translation, ordinary
fresh pad R' and these same parent error and gap thresholds. The
uncoded nonprivate scan uses five seeds of length k and constant
local controls. Thus Q66 first supplies item 1; use paired columns,
**not** the three-identical-stream top step of Q53. The following
replaces that step. Merely switching to the old conjunction
template would still need generator-specific tuples of seed indices.

## 2. Shared public addresses

Once for the whole scalar call draw b independent public k-bit
seeds u_t. Give position l in [M] the public b-bit name

    j(l)_t = R(u_t)_l.

Group the known positions by name and take the first representative
l(j) for each j; use a fixed dummy for a missing group. These are
ordinary table operations on supplied public bits, with no private
input. Missing any name has probability <=b eta + J exp(-n^2):
the event itself needs only the b output strings; substitute them
one at a time for the accuracy calculation and use the union bound
on iid names. **Never** make this replacement while retaining their
seeds. In the publication comparison keep all u_t and the actual
map throughout. Draw the map before any private row randomness.
Programmed columns can depend on it; regenerate them accordingly.

The point of the names is that multiplying a private stream by
any one publicly selected column bit is now exactly one instance
of the same product R(x)R(y). No arbitrary public coefficient has
to enter the leaf. Every address of the published M-bit tables,
including repeated and unselected names, is handled in the proof.

## 3. Quadratic frame records

Use the common padded universal formula of [Q9](../common-affine.md)
Sections 2-3, **without** its garbling. Its private input contains
the description and row, with the column j public. The usual
whole-product commutator conversion gives a list of m=2^o(n)
permutation matrices L_1,...,L_m of size five, product I or the
specified cycle according to the answer, rightmost acting first.
The universal formula fixes every queried bit position. Thus a
letter is either constant in a given row (possibly private), or
chosen by one specified public j_t. Inverses and conjugations
preserve this format. Use the public query type even for coincident
choices; never simplify a letter based on the row. Pad to m>=2 so
each transition has at least one random endpoint.

At each internal boundary i choose T=ceil(2^25 n^2) candidate
5 by 5 matrices U_(i,a) over F2. Each entry is one fresh private
R stream across the M positions, independently seeded in each
row. The endpoints have just U_0=U_m=I. At each position use:

* Grams U_(i,a)^T U_(i,a) for all internal candidates.
* For each adjacent candidate pair U,V at boundaries i-1,i,
  the entries of U^T L_i V if the letter is constant in the row.
* For a public letter with choices L_i(0),L_i(1), instead give
  **both** matrices, for c=0,1,

      U^T L_i(c) V + (j(l)_t + c) D_(i,U,V,c).                    (2)

  Every D entry is a fresh private R stream, independent between
  occurrences (index U,V here by candidate numbers, not values).

Call the resulting scalar tables records. Every record is a sum
of at most seven products R(x)R(y). A matrix entry has five
products because the middle matrix is a permutation; at a fixed
identity endpoint it has one linear term. Write a linear term as
R(x)R(x). The pad in (2) uses R(u_t)R(y), plus R(y) if c=1.
The number of terms is fixed by the public layout, even for
private permutation choices: those only wire the two arguments
of the products. We never publish individual product values.

Read the first candidate with Gram I at each boundary, or use a
fixed default on failure. Such a square matrix is invertible
with inverse its transpose. Use the true branch of (2) and
multiply the selected transitions in order. All intermediate
frames cancel. No test that the candidate itself is a permutation
is needed. This is exact whenever all boundaries have a candidate,
regardless of the stream values. With independent fair raw entries
even a single identity candidate has probability 2^(-25), so
failure per position and boundary is <=exp(-n^2). At actual R
coins charge one ordinary gap per independent frame-entry stream
for this event, which needs no such seeds. Union bounds over all
rows, positions and boundaries suffice. The ordered choices,
matrix selection, balanced products and output test have fan-in
two depth O(log T + log m)=o(n), hence physical expansion 2^o(n)
above whole-product record readers.

**Exact ideal law.** Once private frame and pad streams are
independent fair tables, condition on the complete public names.
For each fixed position compare two lists of the same product.
Set Q_0=I and Q_i=L'_i^(-1) Q_(i-1) L_i. Then Q_m=I, and all
Q_i are permutation matrices. Replace every candidate at i by
Q_i U_(i,a). This preserves the entire uniform law, every Gram
and every active transition, since Q_(i-1)^T L'_i Q_i=L_i.
Inactive matrices in (2) are independent uniform conditional on
the frames; no D entry is reused. This holds jointly across all
positions because the ideal tables are independent across them.
In particular there is no conditioning on successful candidates,
nor an assumption that publishing both unpadded public branches
would be harmless.

## 4. Only the sum of each record survives

For a record with t terms use a cycle of t+4 vertices. Add two
pairs of identical dummy products to the list. At a vertex place
that term's two seeds into (1), fresh private independent incident
edge seeds in slots p,q and 0^k in slot r. Use a fresh edge set
for **each record and row**. The vertex sum is the record plus
(t+4 mod 2) R(0^k); correct this by one known public column.
The zero seed need not give zero. No top interpolation is needed
because the amplified call already works for fixed inputs.

Issue each vertex in ordinary mode with its own uniform W,
shared over rows at that position. Use O(n^2) independent
amplified publications (say T0=2n^2+1) per vertex for majority before taking
the XOR; one may reuse the same W with fresh internal tapes by
the fixed-input guarantee. At fixed W and key the error on a
bit is <=1/(4P) per copy. This gives exp(-Omega(n^2)) error,
also after summing over all record and vertex bits.

For a selected row first program each W by H(s)+H(t') with
t' fresh uniform, where s is the actual vertex key. This costs
eta by one fresh pad; no t' is used elsewhere yet. Switch every
copy to the marked key t' using the fixed-input comparison.
Regenerate all other rows under the same public columns and
banks. The fixed-input guarantee is important: public tag seeds,
repeated arguments and all frame coincidences are allowed here,
not asserted to have the initial independent comparison law.

Now each edge seed occurs only through its stream in the two
incident programmed columns. Replace the streams on a spanning
tree by independent uniform tables, one ordinary gap each. Tree
incidences span exactly the zero-sum subspace by leaf elimination.
Thus, given the marked keys, the programmed columns are a uniform
split subject only to the corrected record sum and the known
H(t') contributions. Use this simulation independently per record
conditional on **all** the records. The only remaining private
streams of this row needed for those records are the frames and
the D entries. Replace them by independent fair tables and apply
Section 3. Undo for the other source.

Explicitly with V total vertices per row, T0 majority copies,
F0 private frame and D streams per row and amplified gap b_*,
the one-side row cost is at most

    V (2 eta + T0 b_*) + F0 eta.

V,F0,T0 are 2^o(n). All auxiliary computations including the other
rows and the public name tables are poly(N). Summing both sides
over I rows and charging the two endpoint verification failures
preserves negligibility. There is no comparison using a generator
output and a retained private seed for the same replacement.

Precompose every public control with l(j) before packing. This
changes one M-bit column to one J-bit column, not J separate
programs. Use paired columns Section 6, counting all options per
letter. Including decoding and corrections the scalar price is
2^o(n)(I+J) M^(1-gamma) in case 1, with gamma replaced by
min(alpha,gamma) in case 2. The public name table and fixed
correction cost at most 2^o(n) J extra. Verify all inputs and
states, with Q48's fixed padding, exact fallback and finite cases.

**Open step.** Construct the initial short compared publication
for (1), or the Q66 coded version. The reduction eliminates
formula-dependent seed lookups and cubic coin products, not the
need to protect the single remaining product of two independent
ordinary streams together with the three additive pads. It does
not deduce that property from the ordinary PRG comparison alone.
