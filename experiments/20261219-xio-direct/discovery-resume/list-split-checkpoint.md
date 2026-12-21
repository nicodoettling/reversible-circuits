# Q239: rotate first, then split one public sum

21 December 2026 on 146675c with direct drafts.
[Q239](../one-multiplexer.md) Section 2. **Forward reduction,
not a completed issuer.** Write p(h) for the parity rate
of h independent rate-tau bits. The two sides have separately
supplied lists of l=T^2 pairs and error columns of rate p(l).

Any invertible mixing of the first legs, with inverse transpose
on the second, preserves their entire product sum. Split a
rotated list into B equal parts of size h=l/B. Draw the B error
columns at rate p(h) conditional on their XOR being the
supplied column. Supply independent fair public controls
U_1,...,U_(B-1) and U_B=U+sum_(j<B) U_j. Use the same
controls for every physical row. No unseen list enters.

The proof can instead use the two honest rotated lists and
put at each part its two product sums, both part noises and
a fresh linear mask, the latter masks summing to the original
one. During each move to this middle only the **opposite**
part noises are free, even though their total parity is given
to the test. Conditional on the still required parity, the
next such bit has bias bounded away from 0 and 1 by at least
p(h)^2. This gives a bounded forward factorization as an
ordinary fresh response plus an independent translation.
Use reverse order of the replacements so that no later part
needs the unknown response coins. The last control is fixed
by parity. The true child comparisons occur only in the middle.

The one-level count gives B=T with one full control per part,
not B=T^2. **Update:** share a binary split's fresh control
between all nodes at that depth. Regenerate the other nodes at
the current control, including already changed ones. The full
list then reduces to one-pair calls, with only 1+log2(l)
distinct selectors. See [the note](list-split.md) for the
proof and remaining one-pair obligation.
