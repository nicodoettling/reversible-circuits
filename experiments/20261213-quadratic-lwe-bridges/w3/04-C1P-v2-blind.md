# W3 C1P v2, blind amendment review

The prior v1 report was frozen before reading input-C1P-statement-v2.md. This report adopts its definitions and 03-C1P-v1-blind.md notation. No proposed proof has been opened. The old counterexamples remain live controls.

**Proved under the amended definitions.** The amended bad probability under F is at most the earlier bound plus
\[
 p^{-(L-p+1)} + \Pr[Z>8ar-p],
\]
where Z is the free B count of the v1 proof. The first term counts one excluded schedule from the exact F family. For all r with p<=4ar the tail is at most exp(2a(r−1)) 2^{-4ar}. Otherwise replace that term by one. This is a valid finite bound, negligible in each specified quadratic band. Under U the probability is at most β+ζ by the same W envelope. The fallback's chosen schedule now fails Good, so the client knows from the literal public fields alone to put X,Y coefficients zero and make zero reads. There is no genuine good preimage of that same signature. The control can use the same zero branch. No hidden or extra charged marker is needed. The fallback table is filled with zeros. Good schedules have ρ>=a and all v1 coordinates are valid. Under U, the conditional law given good tags and A is unchanged. For the one-word support test use the event “bad or first X block in the indicated support”. It has candidate probability one and ideal probability at most γ+q^{k−a}(2h+1)^a. The stronger v1 variant requiring good tags is no longer the same event.

For the revised D let the consecutive subblock sizes be l_i and set C0=Σ_i(2h+1)^{l_i}. A row uses k+C0 cells. A fixed layout of floor(L/a) rows followed by a remainder area of a cells fits the proposed maximum, and L cells suffice for the control. Pad all unused entries with zero. Read costs, counting each address and coefficient separately, are bounded by
\[
 \lfloor\rho/a\rfloor(k+\lceil a/b\rceil)+(\rho\bmod a)
 \le 8r(k+\lceil a/b\rceil)+a .
\]
This is o(ar) on **every** tape. The former alternating witness ultimately violates the upper cutoff. The public transcript remains L ceil(log₂ p)+ak w bits given k,L, including the padded fields on fallback. There is no reliance on a transcript being visible to the complete-word observer beyond those reconstructible data.

**Boundary controls.** For k=1, p=7, a=1, h=b=1, d0>=1. At r=2 or 3 the amended good set is nonempty: repeating one same cyclic shift by one tag of the increasing period gives the required clock (S_j=r(1+j)), all occurrences, enough A nonpivots and ρ=a(2r−1) in range. This works for every legal k and every r>=2. Thus β<1 at every parameter. The excluded increasing word at zero coefficients is a literal identity regardless of q. The lower bound is vacuous for small parameters if its right side exceeds one. A clock-valid no-Y word or a rank-zero restricted coordinate can occur unconditionally, but only full coverage is admissible on the good branch. A coordinate with one run contributes zero and leaves all cross-coordinate operations well-defined. No inversion of a nonunit occurs.

**Conditional finite reduction statements.** For complete words the same padded choice gives J*=nextpow2(Q floor(L/a)), and the same Qε statistical term. If Q or L is unavailable to the uniform test, use the asymptotic gap-search qualification in 03-C1P-v1-blind.md. For the supplied experiment at an efficiently computed good schedule, fix the probing monitor at a nonnegative efficiently supplied threshold t, arbitrary polynomial storage D and F0=floor(ρ/a)>=1. Write J=(Dq)^t, H=q^ρ. In the corresponding uniform-X experiment,
\[
 P_0[T\le t]-4\eta_0\le J/H.
\]
Use as the final hybrid event a Bernoulli test with conditional acceptance
\[
 (4+{\bf1}_{T\le t}-4{\bf1}_{\rm error})/8 .
\]
The three-bit implementation is exact. Its signed gap is that of the desired linear expression divided by eight. Thus for an explicit uniform single-challenge test at one call,
\[
 P_{\rm noisy}[T\le t]\le 4\eta+J/H+
 8\,\mathrm{nextpow2}(F0)\,\mathrm{Adv}_{\rm DLWE-S}.
\]
The all-character cheap-correct estimate in the preceding report also has a finite transfer. A test of acceptance
\[
 \bigl(1+{\bf1}_{\rm cheap\ and\ correct}-{\bf1}_{\rm cheap}/q\bigr)/2
\]
is an exact dyadic test and gives an additive term 2 nextpow2(F0) times its own DLWE-S advantage. Any Q fresh supplied experiments with efficiently computed ranks ρ_i use nextpow2(Σ_i floor(ρ_i/a)) in the corresponding one-event hybrid. For a common efficient upper cap on ranks one may pad to nextpow2(Q floor(ρ_max/a)). For instance, for the average cheap-minus-four-errors expression one may choose a call from nextpow2(Q) indices and add a constant dummy on padded indices. The extra scaling relative to the average is at most two. If the bound is used for individual calls, the one-call formula suffices and needs no averaging. If calls have sequential dependencies, the uniform-input rectangle premise must hold conditionally after the allowed disclosures. No repeated hidden witness is available in this experiment.

**Scope of the lower bound.** The rectangle argument uses the full emitted public field including its literal tags, Q in the multi-call case counts fresh experiments and does not create cross-call memory for a one-word competitor. Adaptive arbitrary cell reads do not invalidate padded rectangles. The term 2^{-iρ/2} in the frequent-error character estimate is essential for low-order characters at composite modulus. A supplied client who knows all actual witnesses evaluates the identical B,X pair with at most the worst-case upper bound above. This is a comparison of views for one fixed noisy input law, with an explicit witness. It says nothing about a client who chooses X.

## Prior and pending regression work

J001 passed on the first independent reference. The complete result is reference-01.json, SHA256 a95aa7761709661d2bf780680ad06e80926341485b91b958a0493923da6f0456. In particular CP-1's cached-value event has posterior intersection 21/2000>1/100 after initial incidence at most 1/10. The selected first branch has mass 221/2000 and conditional second hit 21/221<1/10. Conditioning discarded competing branches and renormalized the remaining mass. No product of those marginal bounds appears in the rectangle proof. The vectors in the clipped Fourier argument are functions of one exact transcript rectangle. Padded stopping does not expose a cache event unavailable to the algorithm. The independence facts for tag blocks are under the explicit unconditioned free-row law F only. U is controlled by one global change of measure. Tiny adaptive-rectangle checks are pending.
