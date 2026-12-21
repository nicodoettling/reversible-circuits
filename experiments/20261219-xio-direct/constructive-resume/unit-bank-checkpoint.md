# Checkpoint: choosing the high translations on a basis

Role 2, 146675c with direct drafts. [Plan](../plan.md),
[arc panels](arc-panels.md), [one-axis program](one-axis-program.md).
**Partial constructive proof.** All matrices in this observation
are supplied spelling factors or forward samples, not private
quantities obtained from a response.

At one tile write the r by W binary opposite factor B as

    B = S N + 2 D      over the integers,

where S has a column basis of B over F2, N is its binary
coordinate matrix, and D=(B-S N)/2 is signed. Pad S,N by
zero columns and rows to size r. All three are private. If
(A-A') B vanishes mod two, then (A-A') S vanishes mod two.
This pays **unit**, not even, translations for all columns
of S at once. Merely using the binary projector on B and
asserting integer equality would miss the D term.

Use one common uniform matrix G with r extra columns g_j.
In the comparison plant g_j=G t_j+Delta D0 (A_j-A'_j)+eta_j
mod 2 Delta D0. Write h_j=(-t_j;unit_j), and E_j for the
carry (12) in one-axis-program with V=1. A response for
message Delta A_j can move its key by h_j. Its carry
changes by -E_j modulo small public doubling columns.
Take r extra high responses at full precision with keys
translated by -sum_j S_jl h_j. The displayed binary
equality preserves all their high bits except for the
ordinary rounding boundary event. Use also r lower
responses mod Delta D0 with keys translated by -h_j.
Those do not need a binary equality.

Include in the read the main carries with coefficient B,
the high carries with coefficient N and the low carries
with coefficient 2D. The total change apart from the
doubling columns is

    -E B + E S N + 2 E D = 0

over the integers. This works even for dependent binary
rows whose real span is larger. Each auxiliary *response*
is released, but not its opening or a choice of basis.
All the responses cost only r columns on the first axis,
not W. At this stage B is held fixed across the change;
the witness need not know which A' will be compared.
I am checking how to retain that saving when the opposite
factor changes and the binary relation uses a shared
global column as in [Q165](../one-relation.md).

## Completed estimate for this step

Use [strip-bank Sections 1-2](strip-bank.md) for the contract
and Delta,q,D0,Q,d0,ell,B0. Here A has nL rows, r columns;
B has r rows and W columns. All sizes are poly(N). Do not
identify this B with the panel matrix in that note. Take the
panel matrix M=[G | g_1 | ... | g_r] uniform mod Q on nL rows
and d0+r columns. Write b1=(d0+r)ell. Main, high and low
each use r independent length d0+r uniform keys mod Q.
The low keys can be reduced mod Delta D0 in computing the
low response. The printed responses are the D0 quotients
as in (3) there, adding Delta A to main, no shift to high
or low, and reducing low mod Delta. Include all the M
quotient and doubling columns J,L as there, and J mod Delta
on the low side. Take independent 2^(10 n^2)-boxes rho
with b1 rows and W columns on L. All products have their
ordinary shapes; for example C_main has nL rows and r
columns. Use the fixed Smith **function** of
[one-axis-program Section 2](one-axis-program.md) on the
forward coefficients of

    Delta A B + C_main B + C_high N + 2 C_low D + L rho  mod q.

The coefficients of each response are B,N,2D respectively,
and for its quotient columns minus the key digits times
those same matrices. The even multiplier is precisely what
lifts low from Delta to q. No key, basis or independent mask
is printed. The absolute error of each addressed read is
at most (2r+r(r+1)) b1 + b1 2^(10 n^2), below q/8
eventually on every tape.

Install and remove the r programmed columns separately
under the ordinary e0(nL) of strip-bank Section 4. In a
one-column comparison the other planted columns are
sampled using the supplied matrix G and independent coins.
The printed responses and all Smith inputs use only fresh
keys of the postprocessor. The translations stated above
are done on the sampled intervening tape. For any one key,
absorb the r extra coordinates times the t_j into the
first d0 coordinates as in (13) there. The result is
uniform given those extra coordinates and all the t_j.
The chance of a bad rounding cell is at most
2^(-d0)+nL r B0/D0, since no step adds more than r errors
per entry. A union bound over the 3r keys suffices.

On good cells the signed digit proof of (13)-(14) in
one-axis-program gives the carry increments in the first
part of this note. With <=r summands of signed digits the
outgoing carry at each position has absolute value <=r+1
by induction, including final wrap. Thus the remaining
coefficient on each L column at each opposite address
has magnitude <=(r+1)(2r+r(r+1)). Translate rho to remove
it. This preserves the entire image and therefore the
literal representative, without assuming that a canonical
function is additive. The Boolean bound is

    2 r e0(nL) + 3r [2^(-d0)+nL r B0/D0]
       + b1 W (r+1)(2r+r(r+1)) / 2^(10 n^2).

The response and direction lists take O(nL (r+b1)) residues,
and all coefficients O(W (r+b1)), at polynomial bit width.
The tile price uses one axis scan for each operand and
poly(n)(r+b1)^(23/5) copies for the addressed sum as in
Q164. For r<=T^2, nL=W, separate tiles have price at most
poly(n)(M/W) T^(46/5) in global choices. At B=0 use the
empty basis with zero padding, and at a full column basis
one can have D=0. The number of issued fields is unchanged.

**Follow-up for the requested bilateral application.**
[Strip bank](strip-bank.md) deals separately with the global
H term, carries in both directions of Q224 and the
arithmetic price of a global quadratic recording. It is the
main report. The basis argument here does not on its own
compare two different B's.
