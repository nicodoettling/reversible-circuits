# A dedicated digit for the bottleneck

Strengthen the cursor walk. Sort top-level assemblies by (q,v),
the numbers of isolated doubled edges and used vertices. Reserve
a leading digit with K possible values, K at least 64(m+1)^2 if
there is a suffix. Every profile is an interval. At any fixed
suffix the number of leading values per interval differs from
its ideal share by at most one. A redraw therefore reaches the
complement of every smaller union with constant probability,
even from its worst state. Include this redraw at each end of
an active step. Suffix comparison still needs only the two flags
at the cursor. Keeping the high digit below its boundary allows
a full suffix scan to expose independent bits. The probability
of even proposing the boundary digit within a linear-length
scan is small. This replaces the earlier leading bit monitor.
Use batches for the reversible version if its longer scan needs
a larger leading alphabet. Preserve the earlier compact checks.
