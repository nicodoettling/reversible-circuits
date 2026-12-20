# Q12 square switch: bounded internal review, 2026-12-19

**Verdict: keep as a conditional scalar reduction.** I get (12.5),
(12.6) and the displayed length saving. The missing construction at
[Q12](../square-switch.md):209-215 is still open. The comparison
should be called an averaged comparison with explicit auxiliary data.
Its second rule need not satisfy the high-load cover condition.

Reviewed Q12 SHA-256
`086e0bcf017149074d9f04f025ca5723541c2da999e18837cc55baa4f30a3147`
against [Q9](../common-affine.md) and the [line proof](../binary-route/report.md)
as identified in [lines.md](lines.md). Use December comparison B,
N=2^n, n/4<=h<=n, Q9's original dimensions, fixed locality d, and
the common public layout. Not a review of external premises or the
same-wire NCT conversion.

## What the proof actually needs

**Qualifications to Q12:7-10,67-123,190-215.**

* Make the common map of lines 97-112 the actual algorithm on **all**
  tapes for this proof. Given H, G and normalized K, compute C and the
  row feature matrices. Solve for each prescribed retained image and
  add fresh independent uniform kernel vectors. Use a fixed bounded
  dummy on inconsistency. If (12.1) holds, each retained line residual
  vanishes, so the supplied expansion witnesses consistency and the
  output has exactly the old uniform fiber law. Even without (12.1),
  consistency alone suffices for correctness: overrides store G and
  every retained reading equals G by construction. At line 47 write
  "trivial or full kernel"; only an affine solution set can be empty.
* Replace lines 82-89 by: Both rules are total bounded algorithms with
  the same canonical output format, at most T distinct column indices.
  Require a uniform per-square bound f0 on honest Cover0 failure with
  **uniform** pads; (12.1) plus the cap suffices. Require (12.3) for
  the actual normalized rules under **programmed** pads. Neither rule
  needs a validity guarantee on those draws. Cover1 is a proof-only
  simulator of K; no coverage of Z, no alternate representation, no
  f1 and no alternate list cap are used. It must run on the G values
  encountered after the seed and coin replacements, without the
  ordinary decomposition or an active-spelling input. Arbitrary-G
  totality is convenient, not an arbitrary-G gap or correctness claim.
* Keep the tuple (A0,W,V,G,K) explicit. This is side information,
  not just the marginal of K or a list of literally printed fields.
  A0 generates H0 and lets the proof resample other ordinary rows;
  the selected G supplies both the desired retained images and override
  values. Line parities alone do not specify those inputs to the map.
  No separate private lists, pad witnesses or seed tapes are needed
  by the test. Say "not supplied separately" at lines 9-10,92-95,211-212:
  the theorem still compares jointly with the displayed correlated
  data. The fixed descriptions and square index can be nonuniform
  advice. No conditioning on their random public data is needed.
* Giving G and K before the map is sufficient, not logically minimal.
  A comparison directly on (A0,W,V, selected square publication)
  after the common randomized map, including every released field,
  would also suffice. Simply deleting G from (12.3) while still trying
  to apply that map is not justified. No need to print all raw G
  arrays, which would cost IM bits. "Smaller" refers to omitting
  private witness inputs, not an implication from the old local task:
  the pad schedule, call size and context have changed.

## Composition

**Conditional (Q12:69-80,114-123,173-207).** At line 72 use independent
uniform M-by-k matrices W_l and uniform k-bit vectors theta_l. In the
pad telescope the challenge supplies both its matrix and vector; shift
the latter by the already computed G_l. The reduction has sampled the
ordinary inputs needed for every Cover0. Each step uses the **same**
current W,V in all squares. Other squares do not program new pads or
draw fresh ones: given A0, their ordinary tapes are independent of
the selected square and the pad draws. Regenerate them at their fixed
current spellings with fresh cover and kernel coins. Thus (12.3) is
used once for a selected square, not once per relative row.

After that change, supply the common A0 and one light-seed challenge
at a time, independently sampling the other rows in their current
modes. Recompute G and all programmed V with freshly known theta,Z.
No selected ordinary list, cap flag or active spelling may be needed
after computing G. Then replace the B full generator arrays. At
uniform coins the joint G law agrees by Q9's formula simulation, and
all other selected fields use the same rule given it. Reverse, restoring
uniform pads before switching the next square.

One direction costs 2 B eps_L + B eps_G + nu. Charge fallback only
at the two honest endpoints, at most J f0 each by a union bound, then
telescope J square changes and q0 fresh publications as in (12.6).
This uses raw lists with total rules: do not inherit Q9's separate
private overflow dummy. If truncation affects Cover0 it must be part
of the compared rule and any resulting honest failure included in f0.
Verify the decoded product on every address and all five states before
direct fallback and public padding. The only external inputs here are
Q9:72-97 as black-box comparisons at the enlarged nonuniform sizes.
No existence or comparison guarantee for the two rules is assumed.

## Concentration and cost

**Proved internally (Q12:125-169).** Condition on fixed descriptions,
A0 and unperturbed seeds, not on G, V or cap events. A flag requires
a light error in the public dependency union. For a fixed column the
row events use independent bits, giving mean at most
p0=(d 2^(-3m))^64 by B<=2^m and alpha=2^(-4m). For raw Z use one
coordinate per row and column. Each independent noise bit occurs in
at most b0=ceil(M 2^(-2m)) indicators. Integrating a bit by Holder
with b0 slots gives conditional b0-norms without adding dependencies;
subsequent b0 powers cancel the previous roots. Hence

    E exp(sum X_j/b0) <= product_j (1+(exp(1)-1) E X_j)^(1/b0).

Since M p0/T <= d^64 2^(-(192-1/2)m), the Markov exponent is eventually
<= -T/(2 b0) <= -2^(3m/2)/4. This is negligible in N even after
polynomial unions. The first-moment bound alone gives only a fixed
inverse power of N. The stronger bound controls the exact high-load
set, not arbitrary Cover0 overcoverage or the gap nu.

**Proved internally (Q12:14-65).** B<=k^(1/8), so B(k+1) fits O_d(k^d).
With fixed 127 slopes the feature count is O_d(k^(64d)). Grouping
the H terms before multiplying by line bits gives one large lookup
per fixed slope occurrence up to constant factors, not per feature.
The whole-product cost including labels is therefore as in line 58.
Relative to IM the rank arm saves b/(d+1)-o(n) log2 bits, and the line
and override arms save at least m/2-O(log n). These exceed
(a+c)/(8192(d+1)) eventually. The Q9 decoder's subexponential copying
and finite table convention still apply. No subset-call factor enters.
