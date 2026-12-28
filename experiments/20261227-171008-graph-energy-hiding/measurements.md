# Can the graph count be read from the measurements?

**Keep as numerical diagnostics.** The point of these calculations is to check the moving gate, the normalization of the posterior, the sign of the physical response and the conditioning of the readout. The graph counts were determined independently. No finite size is used to establish a complexity class lower bound. See the [proof guide](guide.pdf), [raw-data summary](results.jsonl), [test plans](plan.md) and [commands](reproduce.sh).

## Model used in the calculations

The graphs and distinguished edges are in [chamber.py](chamber.py). A vertex precedes each of its incident edges. With the distinguished edge deleted, let \(l\) count the remaining objects and \(L\) count their orders. With it present the number of orders is \(L_+\). In the word a gate for that one edge can move between a region of \(L_+\) orders and a chain of \(N\) positions, each with \(L\) orders. The full graph factor therefore has \(L_++NL\) states. This is the component from the [posterior proof](response.pdf) without additional sections. Letters in the calculation are in execution order, reversed for written products with the rightmost gate acting first.

For these finite tests the word has \(m=l+N+7\) letters and the clock is \(T=m^3\). These small lengths are outside the asymptotic relation between width and length. Every attempt holds with probability one half and otherwise draws a uniform nonwrapping start in \([m-3]\). The ordered quadruple there is redrawn uniformly at its old product on the entire cube, including self. The measured posterior compares this law to adding one compulsory refill before the clock. In particular no graph order is resampled independently during that clock.

The [first six](chamber.jsonl) and [additional four](chamber_large.jsonl) checks match direct grouping by actual window exteriors with the graph decomposition on 10,406,192 state-window cases. The multiset recognition lemma is used before checking literal products of permutations of the gates by squarefree substitution. Extension counts are also checked separately by dynamic programming on ideals. These checks do not include the full long-section constructions, which have their own [interface](renaming.jsonl), [order](fabric.jsonl), [frequency](balance.jsonl) and [mobile-position](shells.jsonl) audits.

## Eigenfunction check

The exact extension pairs in case order are \(16\to48,\ 80\to272,\ 272\to1088,\ 272\to1168,\ 288\to1168,\ 1168\to5760,\ 5760\to34560,\ 7936\to39680,\ 9216\to47136,\ 8448\to42560\). The lengths are 112, 128, 144, 168, 196, 232, 272 and 312. The cut is \(J=26\).

[The solver](chamber.cpp) applies the complete unnormalized generator \(H=\sum_i(1-R_i)\) and uses a projected conjugate-gradient correction with an inverse path on slice means as a preconditioner. The arithmetic is C++ long double. Each solved direction is projected out before the next. The [160 mode records](modes.jsonl) cover up to 2,922,528 states. The maximum measured residual is below \(2.4\cdot10^{-18}\). A small residual alone does not number the eigenvalues.

For each of the two modes separately, [the extrapolation](extrapolate.py) uses the eight measured pairs of eigenvalue and boundary response. At zero the predicted response minus \(J\) is \(L_+/L\). The [first mode](extrapolated.jsonl) rounds correctly in ten of ten cases, with largest absolute error 0.01862 in the count. The same procedure on the second mode rounds correctly in **zero of ten** cases. On the finite grid the second mode can have a near zero at the reference position. For instance the first graph at \(N=112\) gives a response minus \(J\) near −471 in that mode for a true ratio of 3. This failure is retained.

## Bounded-error heat columns

[The integer recurrence](heatcolumn.py) and [its accelerated implementation](fixed.cpp) evaluate a column of the actual transition matrix raised to \(T\). Let \(w=m-3\) and put

\[
 Z=1-(120/2048)H,\quad p=128/(15w),\quad K=1-p+pZ.
\]

Here 1 denotes the identity operator. Each nonconstant refill group has size dividing 120 in these layouts. The code checks the bound of 2048 on 120 times the number of active group terms at any state. Thus \(Z\) is symmetric stochastic and has operator norm at most one. For a sum \(S_T\) of independent steps 0 or ±1 of probabilities \(1-p,p/2,p/2\), the cosine identity gives

\[
 K^T=\sum_{j=0}^T \Pr(|S_T|=j)\,T_j(Z),
\]

where \(T_j\) is the Chebyshev polynomial of the first kind. The scale is \(2^P\) with \(P=272\). Start truncation at \(B=\lfloor\sqrt{4pT(P+32)}\rfloor+1\). With \(B\le 2pT\), the omitted probability is at most \(2\exp(-B^2/(4pT))\) by using \(t=B/(2pT)\) and \(\cosh t-1\le t^2\). The cutoff can grow if the coefficient enclosure is too wide.

For \(a_j=\Pr(S_T=j)\), the generating polynomial gives
\[
  (T-j+1)a_{j-1}=\frac{2(1-p)}p\,j a_j+(T+j+1)a_{j+1}.
\]
All recurrence coefficients are positive for \(1\le j\le B<T\). The true truncated sequence is a nonnegative linear combination of the two backward sequences with unit terminal data at \(B\) and \(B+1\). After doubling positive indices and normalizing, it is a convex combination. Integer floors and ceilings give component bounds, recorded through their total width. Conditioning away the omitted mass costs at most twice its mass in the coefficient 1-norm.

The vector recurrence rounds down at each step. An error propagated for \(r\) further steps is multiplied in norm by at most \(r+1\) by the second-kind Chebyshev formula. Thus for \(\mathcal N\) states the error bound per column entry, in units of \(2^{-P}\), is at most
\[
   (B+1)^2(\lfloor\sqrt{\mathcal N}\rfloor+1)
                  +\text{coefficient width}+3.
\]
The implementation checks mass and strict positivity before taking ratios. [Five whole vector comparisons](accelerated.jsonl) include negative intermediate entries and shorter recurrences. The ordinary vectors use signed 320-bit fixed-point storage and signed 640-bit weighted accumulators. The scaled vectors have norm at most the initial norm plus the displayed propagation error. For the tested sizes the work before shifting by ten or eleven bits and the final weighted sums also fit. Both implementations use arithmetic floor shifts.

## Direct posterior recovery

[The measurement code](measure.py) divides the odds of two neighboring completions sharing a common marked window. This cancels the compulsory average. It reconstructs a heat column up to scale, applies the scalar interval generator and its square, and uses the summed mode divided by its value at the cut. In this small test no polynomial spectral filter is applied. The reconstruction and extrapolation are numerical, even though the input columns have explicit enclosures.

| Case | Expected | Four lengths, 272 bits | Eight lengths, 80 bits | Eight lengths, 272 bits |
| --- | ---: | ---: | ---: | ---: |
| [0](measured0.jsonl) | 48 | 47.09284 | 47.99574 | 47.99973 |
| [1](measured1.jsonl) | 272 | 266.89591 | 272.02658 | 272.00168 |
| [3](measured3.jsonl) | 1168 | 1145.53503 | 1167.91329 | 1168.02911 |

With 64 binary places all three eight-length readouts are negative. At 48 or fewer the ratios do not give enough usable nodes. The worst bound on a recorded posterior probability in the full precision trials is below \(1.5\cdot10^{-65}\). It does not bound the systematic error of retaining one mode.

## Equal-prior comparisons

The [one-bit calculation](coin.py) uses relative odds from each group of four adjacent positions to construct the four probabilities at one fixed window. It passes only binary signs to the decoder. It compares the outer two consecutive differences separately to a trial multiple of the middle difference. The sum of the two estimated ratios yields \(2\cos\theta\) in the single-frequency approximation. The primary positions have \(j=\lfloor0.36 N\rfloor+1\), the cut \(J=8\) and the terminal at \(N\). The one-slot offset centers the three differences at the middle of the four positions.

The signs were computed with rational arithmetic from the stored columns. All recorded odds endpoints are in the interval \([1/4,3/4]\). On this interval the derivative of log odds is at most 6. Six terms suffice for the three adjacent ratios, so an input error \(\delta\) contributes at most \(36\delta\) to log ratios. Normalizing the four probabilities doubles this log bound. The code allows \(512\delta\) in the signed linear form. The minimum recorded comparison margin exceeds that allowance in all 128-step runs. [Results](coin.jsonl) round all three counts correctly at 36 decisions per ratio. At 32 the largest gives 1169. At 28 only the first is correct. The two sign sequences here come from optimal arm decisions on the examples. The procedure does not provide an efficient predictor.

## Reading physical work

[The thermometer calculation](thermometer.py) moves the terminal to \(\lfloor3N/4\rfloor\) and fixes one order at each end. It keeps only the optimum of the one-level work for input windows starting in \([N/4,3N/4]\). For \(q(t)=1/(1+3e^t)\) and the least filling probability \(p\), the interior optimum solves \(p=q-tq(1-q)\) and the maximum is \(t^2q(1-q)\). The numerical implementation uses 102 decimal digits, with residual checks in each Newton iteration sequence. The output value is rounded down to the indicated number of binary places for readout.

[The longer readout](readwork.py) inverts each optimum and reconstructs the relative column backwards by using \(V_i=p_i(V_{i+1}+V_{i+2}+V_{i+3})/(1-p_i)\), with the three terminal starting values set to one. The [shorter readout](three.py) uses only three consecutive deficits from \(1/4\), as in [the binary proof](binary.pdf). In both, the primary evaluation uses the 36 percent location, \(J=8\). The full grid consists of six locations at 30, 32, 36, 39, 42 and 45 percent and \(J=0,8,26\), with all 18 combinations retained. The grid was selected after early pilot measurements. It is a sensitivity diagnostic, without independent held-out sampling. The resolution study uses 64, 96, 112, 128, 144, 160, 192 and 272 binary places. These examples test the numerical recovery, distinct from the asymptotic proof.


### Work measurements by graph

Each entry is the resulting estimate of the count with the edge inserted, using the known count after deletion. Both methods have a full-precision result in all 18 location and cut combinations for each graph. All 216 of those values round correctly. This grid reuses the same heat columns and is not a set of independent replications.

| Case | Expected | Longer readout, 272 bits | Three locations, 272 bits | Three locations, 128 bits |
| --- | ---: | ---: | ---: | ---: |
| [0](readout0.jsonl) | 48 | 48.00000050 | 48.00000007 | 47.99888 |
| [1](readout1.jsonl) | 272 | 272.00000157 | 271.99999955 | 272.00285 |
| [2](readout2.jsonl) | 1088 | 1088.00000147 | 1087.99999494 | 1087.97640 |
| [3](readout3.jsonl) | 1168 | 1167.99998530 | 1167.99998139 | 1167.99809 |
| [4](readout4.jsonl) | 1168 | 1168.00000406 | 1167.99999661 | 1168.02260 |
| [5](readout5.jsonl) | 5760 | 5760.00019205 | 5760.00013005 | 5760.07468 |

Both methods gave six out of six correct at the primary positions for 128, 144, 160, 192 and 272 places and **zero out of six** at 64, 96 and 112. For instance, [the three-location readout](three.jsonl) on case 5 at 112 places returned 8491.66614. The 64- and 96-place trials had insufficient resolution. A fraction of available work and high numerical precision have different roles. The [fractional guarantee proof](gain.pdf) uses second moments and a different time to recover a response, without needing a numerical optimum as input.

## Shorter clock with every terminal

[The signed comparison](proxy.py) uses the **whole** vectors for cases 0 and 1, each at lengths 48, 72, 112 and 144, with the same small \(T=m^3\). The signed-slice engine was first compared entry for entry to the Python recurrence for 2,954 terms at 304 states. For each of the four possible input positions, let \(v_i\) be the complete terminal probability vector after \(T\) from a fixed order. Center the three differences at \(j=\lfloor 9N/25\rfloor\) in the one-based indexing of the notes. For \(r=0,2\), the arm contrast for a table in the equal-prior proof is
\[
  \frac1{32}\big((v_{r+1}-v_r)-t(v_2-v_1)\big).
\]
Choose the finite pivot \(t_0\) for which the displayed vector sums to zero over the right half of the chain positions. This is a reproducible way to pick difficult comparisons without assuming the exact first-mode pivot. Use \(t=t_0\pm2^{-k}\) for \(k=8,24,40,80,120\). The finite audit uses rational table coefficients before a possible midpoint grid rounding.

Compare this contrast to the shorter-time law from the quarter position minus the law from the three-quarter position, each from an independent uniform order. Use \(\lfloor T/c\rfloor\) attempts at divisors \(c=2,4,8,32\). Normalize each signed vector to unit 1-norm and compare with the orientation predicted by the displacement. The sign of the proxy in the work check is measured against the ideal amplitude minus the conditional profile contrast. This feasible amplitude earns at least three quarters of its mean square by the work identity. The proxy mean is reported in units of the root mean square amplitude.

Columns and the primary signed comparisons are computed with integers. If an approximate nonzero vector \(x\) has 1-norm error at most \(e<\|x\|_1\), normalization costs at most \(2e/\|x\|_1\) in 1-norm. The sum of both allowances is recorded before final conversion to decimal. The auxiliary amplitude and its normalized response use floating-point ratios after forming the integer signed contrast. The pass criterion for the direction check is a 1-norm error at most 0.05, chosen for this diagnostic. The general proof needs the separate spectral error bounds there.

**First grid.** All 640 [trials](proxy.jsonl) fall below 0.05. All 640 give the predicted sign for the amplitude test. The largest allowance before conversion is below \(1.5\cdot10^{-15}\). The largest measured 1-norm errors across the grid by divisor are about 0.0142, 0.0142, 0.0142 and 0.0186. At divisor 32 the proxy response ranges in absolute value from 0.6038 to 0.8118 times the root mean square amplitude even though the smallest actual arm advantage is about \(2.5\cdot10^{-55}\). These examples help explain why a short-time response can be measurable. Their clock ratios are chosen for the finite check. The asymptotic proof sets its shorter clock using the desired inverse-polynomial fraction.


**Follow-up near indifference.** The [336 further trials](stress.jsonl) use graph 0 at lengths 112 and 144, graph 1 at 144, the same two difference ratios and the same two signs. This follow-up deliberately concentrates on the least stable cases. Each table entry below is a number of passes out of 12, for the indicated exponent in \(|t-t_0|=2^{-k}\).

| \(k\) | Direction at \(T/4\) | Direction at \(T/32\) | Amplitude sign at \(T/4\) | Amplitude sign at \(T/32\) |
| ---: | ---: | ---: | ---: | ---: |
| 120 | 12 | 12 | 12 | 12 |
| 122 | 8 | 8 | 12 | 12 |
| 124 | 4 | 4 | 12 | 12 |
| 128 | 0 | 0 | 12 | 12 |
| 136 | 0 | 0 | 6 | 6 |
| 144 | 0 | 0 | 6 | 6 |
| 152 | 0 | 0 | 6 | 6 |

At \(T/128\) and \(T/256\) no trial in this follow-up passes the direction threshold. Already at \(k=120\) their maximum differences are about 0.178 and 0.392. The largest normalization allowance in the follow-up is below \(6.3\cdot10^{-15}\). In this finite grid, either an overly short clock or a table too close to the finite pivot can spoil the direction estimate. The sign of this particular control persists longer. Neither result implies that one fixed time fraction or a single numerical tolerance will work generally. The [asymptotic proof](before.pdf) separates the first-mode coefficient from the higher-mode error and uses an explicit promise on the comparisons. The proof does not identify the finite right-half pivot with the exact first-mode pivot.


## Integer engines and the late timing adjustment

The first five cases for the work measurement ran serially. The sixth case grows from 136,576 states at length 112 to 370,176 at 312. To finish the last two lengths within the run, [the same implementation](fixed.cpp) also supports three low-priority threads using the compiler's OpenMP runtime. Each tile has 4,096 output indices and reads the old vector before the barrier. A class crossing multiple tiles is summed completely from the old vector in every relevant tile and applied only to output indices owned by the tile. The only change of arithmetic order is addition of unsigned limbs modulo the fixed precision. As in the serial implementation all intermediate values lie within the available signed range.

[The validation](tiles.jsonl) compared every 640-bit output entry of the serial and tiled versions on a full 6,781-term run and two shorter recurrence prefixes. The signed 17,488-state check crossed 3,364 classes and the 136,576-state check crossed 117,861. All three vectors matched exactly. The ongoing serial binary for length 232 was unchanged. For the next lengths the same Python driver used the validated tiled executable. The [reproduction script](reproduce.sh) separates those calls explicitly. The serial option is also available on the same inputs.

## Direct comparison with the one-attempt transition matrix

[The direct program](direct.py) constructs every window class from the literal words on the smallest graph. It updates the full transition vector by ordinary steps, using exact nonnegative integers with a common denominator. This route uses neither the Chebyshev representation nor the decomposition of the moving position for its exact reference. The same product recognition lemma is used to check the window classes.

| Mobile interval | States | Attempts | Bits of unreduced denominator | Largest observed error in units of \(2^{-272}\) | Bound in the same units |
| --- | ---: | ---: | ---: | ---: | ---: |
| [8](direct.jsonl) | 176 | 8,000 | 95,955 | 477.71 | 68,441,508 |
| [16](direct16.jsonl) | 304 | 21,952 | 275,514 | 1,082.06 | 164,170,223 |

Every entry passed its bound by an exact integer comparison before rounding the displayed numbers. The larger check used about 445 seconds of wall time. This validates the tested columns, without extrapolating finite accuracy into an asymptotic hardness result.
