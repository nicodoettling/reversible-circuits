# Q15 internal review, 2026-12-19

**Keep the conditional reduction**, including [Q15](../resilient-shares.md)
section 6 with r=2n+1. The open issuer still needs weak symbol accuracy
and uniform vanishing *joint* variation. No new premise or construction
is inferred. Reviewed SHA-256
`c673d216f8a1bf59f9a19cfe73b9149c369f46a6aaf8be73ad95a3d4432b4035`.

**Clarify lines 223-230.** Use the Q12 common map separately in each
square on every branch. A dummy may follow inconsistency of the public
image equations given the compared data, not a separate private check
of (12.1) or of an old list cap. Include normalization of K in the
compared law. Not printing a flag alone does not justify a private
branch. The selected **square** comparison covers the complete party
publication. With this reading all bits of a fixed symbol use one
square, so eta<=f0. Alternatively a valid programmed Z cover gives the
correct retained images and overrides in C0. The bounded predicate
"normalized symbol differs from this fixed correct value" transfers
its error to R at cost delta+alpha, giving lines 243-250 without
conditioning on validity.

**Algebra and exposure (46-146).** Degree d1 t<=L, and h_U has t+1
distinct roots. Multiplication maps the L-t free coefficients bijectively
to the degree-<=L kernel of those evaluations. The seed for U occurs
in no exposed input; use its one replacement stream consistently at
all recipients. Every different t-subset has an exposed recipient;
sample its seed once and reuse it. With the replaced stream, conditional
on the remaining data, each column is uniform in the fiber determined
by the constant and exposed evaluations. Exposed shares are uniform
independently of the constants by Q14's Vandermonde argument. Discard
hidden shares before changing the garbling coins. This gives
gamma<=4 B eps_u, also for smaller exposed sets by projection.
Condition on all party inputs only for issuer independence; average
back before exposure. Q14's signed tail remains negligible since
t+1=Theta(n) and delta=o(1), with 3^P polynomial in N.

**Accuracy (113-145,254-294).** Normalize each symbol bit by the fixed
whole-product test. Two accepted polynomials agree at >=P-2e>L points,
so the decoder is unique and correct through e bad symbols. For vanishing
eta the subset bound (15.3) works. For fixed eta0<tau, the conditional
moment is bounded by exp(P eta0(exp(v)-1)); e+1>tau P gives exp(-cP)
for small fixed v>0. A fixed scalar address needs only its 2^o(n)
outer offsets, not all IM symbols. Thus rho=2^(-Omega(n)) uniformly.
Independent complete unchecked packages, with fresh sharing, masks,
garbling and issuers, give error <=2^r rho^(n+1) per address. Union
over 2^h now costs only 2^(-Omega(n^2)) in total. Vote on decoded
scalar bits only; verify and fall back once. This gives line 281:
r multiplies the unchecked comparison, not the two fallback charges.
No independence between addresses is needed. The fixed eta0<1/2
variant works because 1-2 tau>lambda>0 preserves both distance and
linear exposure; use the corresponding eventual finite cutoff.

**Price (70-76,150-219).** Fix d,m,u before d1 and P as specified.
The 2^P u input term is below k. M' need not be 2^(b+o(n)); use
the explicit width M 2^(12P+O(log n)) and M' samples in Q14's inner
comparison. This fits 2^(2b), and the rank saving dominates the line
saving since b-512dm>=512m. The conservative exponent charges are
12P for width, 768P for decoding, 12P extra offsets and 7P for
interpolation/OR, totaling 799P before lower-order terms. Thus 1024P
suffices; P<=m/2^20 leaves the stated m/3 saving. The outer decoder
and final majority add o(n) depth, with no full-length padding per
package before voting. Only the original Q9 black-box comparisons
at enlarged nonuniform sizes enter; accuracy and variation for the
actual weak issuer remain unproved.
