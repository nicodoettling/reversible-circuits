# Per-move timing check

Measure the reference implementations in the parent experiment without
changing the kernels. The target is global uniform on ordered fixed-length
transposition words of identity product, rightmost gate first. Test whether
checking the known condition, constructing tables, and actually drawing
a replacement have different costs. Timings are empirical and conditional
on an input and branch. No inference of mixing speed.

Use the parent run's half hold, quarter uniform nonwrapping adjacent pair
refresh and the remaining quarter on either equal jump and scatter branches
or the symmetric prefix test. Default extra_period=1. Force only the
specified branch coins for isolated timings. Verify the product separately.
Sparse N=m=L in {20,40}, K=2, default cutoff. Long N in {20,100}, ell
four times the Section 22 threshold, m=2 ell. Seeds 71,991,1543. Compare
first run and cached runs, both directions, and a single raw completion.
Use the local Python interpreter and standard library only. Failure modes
include cache confounding, timer noise, input dependence and rare expensive
fallbacks omitted by tiny samples. No chain trajectory or burn-in.
