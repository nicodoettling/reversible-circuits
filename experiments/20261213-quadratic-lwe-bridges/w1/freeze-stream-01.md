# W1 optional C1 statistical one-way control O1, statement only

13 Dec 2026 UTC. Use exactly [L1](freeze-law-01.md) production parameters, gates, global U and rightmost-first convention. Let k be positive, \(L=rp\) a public nonnegative polynomially bounded length, with primary \(L=p\lceil n^2/p\rceil\) computed from k alone if desired. The machine is a uniform strict polynomial bit-time sampler with iid fair bits requested once on demand and irrevocable left-to-right complete-symbol output. No readable output, tape rewind, advice, time information, prior storage, hidden setup, side input or communication. Charge all readable mutable information, including retained randomness, addresses, timing used later, buffers, counters and control. Public k,L and irrevocable output are free. The observer sees the entire symbolic word and the parameters. There is no computational assumption. This is a statistical control, separate from the GQ cryptographic constructions.

## Algorithm

Reject infeasible lengths and output the empty word deterministically at length zero. For \(r\ge1\) set
\[
 f=\lceil\log_2(k+1)\rceil,\quad t=\min(r,1+f^2),\quad u=\lceil\log_2 p\rceil,\quad b=tu,\quad
 \kappa=k+\lceil\log_2(L+1)\rceil+8 .
\]
Use the clock equations of L1, drawing J and every free index by reducing \(u+\kappa\) fair bits modulo p. Emit the first \(L-tp\) letters with independent uniform raw coefficients, tracking their endpoint and remaining clock-column sums. Draw the remaining \((t-1)p\) free indices and complete the last row from the clock. In this tail retain only the last position and index of every A class and the positions and indices of all B, X and Y occurrences. Reserve capacity for \(4p\) of the latter. If this would overflow, or any of the M classes is missing in the tail, use the deterministic endpoint-correcting fallback below.

For the other schedules, precompute coefficients at every non-A tail position. Draw raw coefficients independently uniformly except the last positions of B, X and Y classes. Solve the last B and X entries to cancel their full signed sums and the last Y entry to cancel the complete center, including prefix contributions. For each column j modulo p, the retained positions have fixed indices. All unrecorded positions may contain any A index whose recorded last position is later. Require the exact remaining column sum. Discard the original unrecorded indices and draw them afresh in output order. At each such position, let C be the number of allowed completions of the current column from the current position. Use rank \(\lfloor Cx/2^{b+\kappa}\rfloor\) for fresh \(b+\kappa\) fair bits x and select the corresponding next index in increasing order with multiplicities equal to remaining completion counts. Discard the residual rank. Counts use modular sum DP and exact integer reconstruction using small prime powers. For each A occurrence draw a fresh uniform coefficient unless at its last position, which is forced to close its full signed sum.

Fallback for \(t\ge2\) uses the first tail row in increasing order, all further rows of zero indices except the last row which is determined by the clock. Only the first tail row has nontrivial coefficients. Its A+, B+ and X+ coefficients are negatives of the corresponding prefix displacements, and its Y coefficient is the prefix center. Other coefficients are zero. At \(t=1\) all classes occur, the non-A capacity suffices and this fallback is unnecessary.

## Proposed claims

1. Every tape emits a length-L identity. Time is strict polynomial in k,n,L including all parameter generation and precision. Peak space is \(O(n)\) bits at polynomially bounded L. In particular no \(p\log^2 k\)-letter suffix is retained.
2. With \(\alpha=(4a+1)/p\), \(\zeta=(1+(q-1)\exp(-(r-1)))^M-1\), one-word TV is at most
\[
 \zeta + M e^{-(t-1)}+\min(1,(e(t-1)\alpha/3)^{3p})+2^{-k-7}.
\]
It is negligible at the primary length and uniformly throughout each fixed positive quadratic band. Any polynomial number of fresh calls incurs at most the sum of errors, also for postprocessing up to that cap.
3. No statistical efficiency lower bound follows from O1 alone. Combined with a valid \(\Omega(n)\) lower bound in the same model, this gives a matching order of statistical peak space. No claim concerns unrestricted sampler runtime.

First falsifiers. Check that the summary preserves the distribution conditional on all final column sums and class positions, including repeated indices, signs, gaps, nonunit p, Y before other pivots and nonzero prefix centers. Check zero, maximal and late fallback tapes, especially overflow after a nonempty prefix. Compare all completions of compact summaries at tiny C1 parameters. Exercise modular reconstruction beyond one modulus, a grid with an atom boundary, all-zero-tail clock targets, and all lengths through two turns. No external prime-density premise.
