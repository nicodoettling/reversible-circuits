# W3 intake and communications through the v2 challenge

First and second incoming messages and first two outgoing responses appear in 00-input.md, 01-endpoints.md and 02-preflight.md. Further messages below are preserved in full as received or sent. The four exact statement files are in input-*.md. The hash checks confirmed all permitted sources. No other worker files have been read.

Incoming

> Two further blind statement challenges available in experiments/20261213-quadratic-lwe-bridges/coordinator/ only: C1R-statement-v1.md (fab331015d76450de81b342271f33a208d489fafad6dd2f0551d4577675a493f) and C1P-statement-v1.md (f697182c80abb0128c4e48efeebbca07047c2be359bf3d0d5b9dea327ac63d7b). Prove or falsify each, including scope of resource and no extra communication. Preserve input and reports before any informed review.

Outgoing

> W3 E0 frozen now. Please serialize via bounded.py (run.json, AS 16 GiB, aggregate 1 MiB) child /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w3/blind_reference.py reference-01.json. Fresh bare .json name writes atomically under w3. Expected <120s, <256 MiB, <200000 concurrent logical records, <128-bit counts/fractions, <32KiB output. SHA256 2393566b8dd46025268fb9eea576b87afa4d14ca105118d75c654aecbd694420. Details w3/02-preflight.md. I have not run it. Please send wrapper command/baseline for my report.

Incoming

> J001 passed at 20:39:09 UTC base 4b5cb79bf83783255d84557a24dc89490fa559d1. Wrapper /usr/bin/python3 -B [absolute bounded.py] --run-file [absolute run.json] --timeout 180 --memory-gib 2 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w3/blind_reference.py reference-01.json. CPython 3.14.4. SHA a95aa7761709661d2bf780680ad06e80926341485b91b958a0493923da6f0456. You may inspect.

Incoming

> Once you have frozen your own view on C1P v1, also review coordinator/C1P-statement-v2.md (0d9751a241bfce895c9aeb8b2c3f47c09a3a473055b3a9fdd840e03af01a2988) as a separate statement-only challenge. Continue preserving blindness.

Outgoing

> Blind C1P v1 resource claim provable, even with 4/3 in place of 3. For each good public field P and cheap transcript, subprobability of (B,X) is a_b b_x by private rectangles (Y can be local random given x). Let U atom cap u=U(P)/Q², Q=q^ρ. Clip min(a_b b_x,u)=integral_{t>0} 1[a_b≥t] b_x 1[t b_x≤u] dt. Primitive Fourier matrix ω^{B·X} has norm √Q even for composite q. Cauchy in t bounds signed sum of clipped masses times phases of Y by √(u Q μ), μ=Σ a_b b_x. Its real part ≥ μ−e−2r with e=Σ(a_b b_x−u)_+, r mismatch mass. Thus μ≤4/3(e+2r+uQ) by Young. Sum e≤δ by projected TV, r≤δ by identity error. Bad fields ≤γ+δ, transcripts ≤(Dq)^t, as claimed. Supplied uniform inputs bypass clipping, 4η+M/Q by Young 1/2. For frequent errors bound cheap success by Pr[cheap]/q + q^{-1}Σ_{i=1}^w 2^{i−1} min(1,√(M 2^{-iρ})) by all character orders, M=(Dq)^t. v1 fallback may need non-identity-preserving signal unless table sentinel or dummy decomposition, checking now.

Outgoing

> Frozen w3/03-C1P-v1-blind.md then opened v2. v1 fallback signature always passes Good, private charged table flag or BA[0] sentinel on fallback required. v1 worst-case o(ar) false via one free increasing row then alternating B+_0 X+_0 throughout r−2 free rows, ρ=Ω(L). v2 explicit exclusion/high-rank test resolves both. For lower bounds pad private early stops with deterministic repeated reads up to t (unpadded paths need not be prefix-free), merging into valid rectangles. This gives ≤(Dq)^t cheap transcript count. v2 supplement finite transfer can use one signed test of (cheap−4·error+4)/8, range [0,5/8], hence 8·nextpow2(floor(ρ/a))·Adv.

Outgoing

> F2Q standalone generic replay alternative under its own DLWE: take smaller dimension j=ceil(k^c), m'=j², w'=ceil log2(4j), challenge modulus 2^{6w'}. Retain H plus 6jw'+m'·ceil(log2(2m'+1))+j seed bits. Lex inverse-CDF approximate all m' errors (support ≤(2m'+1)^m', TV≤2^{-j}, exact denominator 2^{2m'^2}); slack 6w'(m'−j)−m'v−j≥m'w'−j>0. Reuse H by state-suffix hybrid. Replay stream to fetch arbitrary uniform-Y comparator fields, one-pass emitted words. Charged memory O(j^4+log k), polynomial time, e.g. c=1/2 gives O(k²). Uniform asymptotic reindex via polynomial enumeration of k with ceil(k^c)=j and empirical choice of signed gap. Same idea shrinks C1R as desired. No contradiction to unchanged tapes.

Incoming

> One last optional control statement-only challenge, w2/freeze-f2q-s-01.md e44a98c9e4caa33eb643870017a853d5a8cfac51f5379b6ad58c0b9f5be7934a. Please include after the others if appropriate. Save full reports, let me know when ready for informed review.

The optional control statement has not been opened at this point. General comments about a compressed expansion in this log are independent of its exact formulation. In references to the full input set above, the four first statements exclude the fifth file input-C1P-statement-v2.md, also preserved.
