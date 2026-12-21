# Q198: remove the one-sided terminal restriction by signed plurality

Role 2 on 146675c with direct drafts.
[Q198](../whole-history.md), [Q110](../sorted-mixture.md),
[frames](history-frames.md), [Q197](../price-history.md),
[contract](../plan.md). **Unconditional transfer and symmetric
price alternative.** This removes the terminal m issue of the
frame note for the overall comparison goal. It does **not**
guarantee the original Q198 call with a positive score sign.

## 1. Why the actual winning label is present

At the parameters of Q198, allow a call to supply a word W
of length <=h=max(1,s(n)) and a polarity l=+1 or -1, with

    E_D l ([W(x)=P(x)] - [W(x)=y]) >= gamma.

Or just require absolute score >=gamma and select l from
the table. The word is an ordinary positive n-wire word;
l is one bit of offline scoring data, not a negative gate.
Take gamma=1/(64B) for a positive integer B polynomial
in n, or the larger regime below. Every selection is
table-only for this argument. Use chronological letters
with positive distinct-wire NCT, unordered controls,
rightmost gate first in products, padding by internal no-ops.

Run Q198's boosting proof with that signed comparison as g
and q=ceil(64(n+1)/gamma^2), eta=gamma/4. It uses only
|g|<=1 and the stated mean. For each x,z put

    C_x(z)=sum_(j<=q) l_j [W_j(x)=z].

The total unnormalized mass decreases to at most
exp(-eta gamma q). If a rival y tied or beat P(x),
the individual mass of (x,y) would be at least
N^(-2) exp(-eta^2 q), by ln(1-u)>=-u-u^2 for |u|<=1/2.
This contradicts the total bound. All actual weights
are rational of polynomial bit length as in Q198, now
with O(log(B+1)) bits added per update on unnormalized
weights.

For large n, q<N-1. Thus for **each** x some rival
receives exactly zero, simply because it occurs nowhere.
The strict winner P(x) must receive a strictly positive
signed count. In particular P(x) occurs in the literal
list. No positivity of the other counts is needed.

This is a full selector for Q110 Section 1. For each
candidate i count

    sum_(l_j=+1) [W_j(x)=W_i(x)]
      + sum_(l_j=-1) [W_j(x)!=W_i(x)].

This adds the same constant (# negative signs) to each
signed count. Choose the first candidate with maximum
count. The circuit uses only word outputs and fixed
polarity literals. On **every** possible input to the
selector the index is one-hot by fixed ties. Q110
Section 4's comparison circuit works without an extra
counting layer: just complement selected equality bits.
The error count is zero on the successful sequence.

For a polynomial B the word count is polynomial in n,
depth O(log n). More generally take
B<=2^floor(n/10^6), so log2 q<=2n/10^6+O(log n).
With alpha=1/4 this is below alpha n/1000, and the
depth <=1024 log2(q+2)+O(log n) is below alpha n/16.
Thus Q110 gives bounded poly(N) generation, an exact
positive word on the same wires with public length
2^floor((1-1/80000)n) eventually, including the stated
finite and padding conventions. Everything is common for
equal tables even for unequal spellings; the complete
comparison gap is zero for all tests and fresh calls.
As in Q198 this conclusion requires the calls to
succeed. No claim is made for returning the input on
a blank.

## 2. Symmetric game including the last step

Use Q198's graph space, c=(f-d)/2 fixed at the root,
b=[id], f=[P], and the same residual objective (198.2).
Use layer caps **B on every layer**. Allow both signs
on emissions with unsigned incoming mass, exactly as
in Q196. The unfolded response Y is now a signed linear
combination of actual graphs with total absolute mass
<=B. Pullbacks along the path act on b by the literal
inverse word. The root scalar term is still exact and
each residual below it still contributes at most its
norm by absolute visiting mass, hence (198.3) remains
valid. In particular C<=1/2-1/128 gives an individual
signed score >=1/(64B) by normalizing the path magnitudes
to B and allowing the rest as zero. Choose by successive
conditional expectation using the Q198 sums with a
polarity bit. This is a true member of the signed
contest in Section 1.

Use absolute values inside sigma as in Q196 and use
Q198's 1/256 additive price tolerance with gradient
bound 2hB. The root scalar cancels in regret as before.
If B sum sigma_i>=1/64 then C<=1/2-1/128, so extract.
Otherwise all prices except the fixed root are in
individual unit balls and

    sum sigma_i < 1/(64B),       |<L_g z_(h-1,a), b>|<=sigma_h.

The root is still c, not a mixture or a normalized
guess for a true path. Q197 applies to both orientations
of all internal prices and all their convex combinations.
The root selector just uses c. In particular (9) in
the frame note applies with arbitrary public additional
selectors at these parameters. No negative output
probabilities are involved.

## 3. Concrete frame consequence

Take any integer polynomial R>=1 in n and set B=16R,
T=(512hR)^2. Thus the number of trials is polynomial
in n even after this change. With h>=2, let the frame
projections through h-2 in [the frame note](history-frames.md)
have coefficient costs <=R. On any all-price history,

    sum_(i<=h-2) R_(i-1) d_i >  1/2 - 1/64.                     (S)

Indeed (13) has left side 1/2. The signed terminal
bound gives m<=R sigma_h without testing **any**
negative tails: the responses in (9) use the same
time t at the two cuts, and the penultimate vector
each time belongs to the symmetric current hull.
This costs no more than R/(64B) even for a signed
combination. More precisely all sigma charges together
are <=2R/(64B), and h R (2/sqrt(T)+2/T)<1/128.
This proves (S) with slack. For h=2 this forces an
exit; direct enumeration works as well. If T is instead
permitted polynomial in N the argument works also for
16R<=2^floor(n/10^6).

In particular the only test left in this frame version
concerns the ability to keep responses in well-conditioned
spaces across the interior cuts. No reference-support
selector or favorable one-sided terminal measurement is
required. Using the full pulse spans always makes the d_i
zero, **not** the coefficient costs small. This is the
first missing step of this approach. It is not a new
assumption about the feedback or the underlying source.
