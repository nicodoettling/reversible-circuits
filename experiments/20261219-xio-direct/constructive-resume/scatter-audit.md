# Q162 audit: repetition before the final cycle

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q162](../scatter-cycle.md), [Q161 audit](weak-pool-audit.md),
[rank transfer](rank-transfer.md), [absorption](absorbed-bottom.md),
[signed proof](report.md) Sections 4-6. **Keep the transfer.**
No blocking issue in the XOR-shift version of the draft. It
preserves the signed interface, including one- and two-vertex
conditional completion. It does not construct the required
literal vote. No new assumption, inference or testing.

## Exact scope

Write R for the least power of two >=n^2, M1=R M. This R
is a repetition count, not the incoming tile rank R2. The
Q160 and Q161 inputs required of the vote have M1 addresses,
R times as many iid tiles, the same per-tile widths, W, T
and k_b. The actual smaller backend uses t=T/B, B=2^(2
floor(v/8)), k_*=k_b/B, with M1 samples. This is not a
claim that an issuer certified only at M has the new bound.
An explicit lower bound on mu that permits bounded computation
of L is needed. The full public-setup convention of the Q161
audit still applies. Never expose the scattering to the child
procedure or specialize its query schedule to it before the
child output is fixed. It is fine to include the scattering
itself and dependent wiring in the final test.

With L=ceil(1024/mu^2) and beta<=mu^2/(2^18 C), C=2^100,
Q161 gives at a fixed designation, including its inputs,

    Boolean gap <= 1025/(2^18 C)
                 + 4096/(B mu^2) + 1024 exp(-128).

Here 1024 exp(-128)<2^(-174)<1/(128 C), and the middle
term is o(1) even at mu=T^(-1/4096). Thus the budget is
<1/(16 C) eventually. Only designated overflow was charged.
Checking all **expanded** answers and switching overflowing
real rows to clear ensures the deterministic M1/1024 cap
at every row. The designated Sim needs only the supplied
expanded table, including during verification; it uses dummy
on overflow. No premise about acceptance-conditioned laws.
For the direct bottom option the same cap and comparison
must be proved by the suggested algorithms.

## Honest recovery

At fixed full parent (G, all row inputs) and fixed E, pad E G
with zero columns to k_*. Only copy the constant terms of
the product factors, permuting them according to their two
address axes (the same copy index on both). Use fresh three-bit
linear coefficient vectors independently **per expanded entry
and row**. With (D1) on E G and the literal common (160.1) tapes
at both ends, termwise cancellation is exact: the seven true
answers have sum E Z. In particular the y share is a single
vector per color and row, not R independent y inputs; the
fresh matrix columns already have M1 entries.

At each individual vertex, conditional on any E and the
parent, the full input with all I rows has exactly the same
law. In each color there is a matrix left free after specifying
the incident matrices. The two private port columns are
independent uniform even conditional on the color shares,
the factor evaluations are independent uniform with fresh
coefficients, and the extra port arrays are independent on
different edges. The row ordering, setup generation, any
selection from a list, vote coins and cap checks are local.
Thus the **true table together with the actual reported
reader**, and hence its entire error set, are independent
of E at that vertex. Independence of just the published
reader would not have sufficed. In particular the production
order is: fix the ordinary expanded child on all M1 addresses,
then precompose its controls externally for the physical read.

For a fixed vertex, row and original x, condition on just that
vertex's error set. Let p_j be the fraction of copy j in it.
The fresh uniform XOR shifts are still independent and the
number of marks is a sum of independent Bernoulli(p_j) with
sum_j p_j<=R/1024. The p_j need not be equal, and even p_j=1
is allowed. The exponential moment at log 2 gives the bound

    exp(-(log(2)/16-1/1024)R) <= exp(-R/32)

for >=R/16 marks. Uncondition before combining across vertices.
The decoder is majority over copies of the XOR at all seven
corresponding positions. Fewer than R/16 marks at every vertex
implies fewer than R/2 corrupted copies regardless of aliases.
Thus rho<=7 I M exp(-R/32)=2^(-Omega(n^2)) bounds any wrong
parent bit. This needs no hypergeometric assumption. Using
one common shift for all R copies instead would not give the
display. XOR shifts are particularly convenient because they
require exactly R log2(M) fair bits.

Use exact exhaustive parent verification and its ordinary
clear fallback. For comparison replace the genuine verified
parent by the always-unverified one **before** signed expansion:
these bounded [-1,1] expectations differ by <=2 rho pointwise
for every fixed parent. There is no charge multiplied by
2^R or by the count of low-exposure sets. The clear layout
is present with fixed disabled fields on the unverified side.
This check concerns honest readers using the prescribed
five-state Boolean conversion; invalid outputs of a simulator
need only have a bounded total parse.

## Signed comparison

1. **Arbitrary tables.** The higher interface stays at M.
   For an arbitrary current Y, generate a fresh E, a zero
   dummy parent for the target and the ordinary companion
   inputs. Shift at the indicated hole by E(Y+Z_dummy).
   This is independent of the specific fresh child tapes.
   The shifted child simulator is a positive kernel on
   arbitrary M1-bit arguments. No successful majority or
   parent fallback is required in any simulated term.
2. **Stops.** Draw E first. Conditional on it and the
   prescribed parent, two nonneighbors together touch four
   distinct edges with <=2 in A and <=3 in B. Complete each
   color by XOR to E G, drawing the other free matrices
   independently. For each expanded input coordinate the
   two evaluation forms at distinct nonzero 3-cube points
   have rank two. Conditional on the two supplied input
   bits, generate the remaining linear coefficients with
   their uniform conditional law at that coordinate's
   prescribed constant. This works even when constants
   coincide across copies. Complete the private port pairs
   using fresh y splits and the supplied translated/untranslated
   private columns, copying the entire gate and factor tapes.
   The unused edges have their genuine independent private
   data. This samples the right conditional context on two
   independent *full enlarged* input-output challenges.
   It never needs a response instead of a private input.
   The same one-evaluation procedure suffices beside the
   positive shifted simulator. All peers, scatter-dependent
   layout and majority are inside the joint test.
3. **Completed terms.** At fixed G,E keep the companion
   context and target exposures of size zero, one or two
   neighbors. Two neighbors contain only one internal edge:
   both ends involve just one uniform color share. Exposed
   factors have the independent evaluation law above, and
   the two ends of the internal edge have the same Q160
   factor tapes. Their joint distribution is independent
   of the target parent inputs. At each surviving tree edge
   use one full M1-sample ordinary input via (T2) of the
   rank-transfer note. Complete the matrix class on E G,
   recomputing dependent fields and companions, not invoking
   a comparison conditional on an old matrix. Use the same
   transformed response and its prescribed translation at
   the two ends. Neither child needs the target tape.
   At fixed remaining data the full M1-bit tree incidence
   map is bijective onto the surviving tuples with total
   E Y plus the exposed tables, also on the shifted dummy
   side. Even though E Y lies in a subspace, the individual
   random tree strings do **not** lie in that subspace.
   The three signed coefficients cancel as before. Majority
   only postprocesses the resulting joint laws; no step
   distributes majority across signed or XOR terms.
4. **Return to M.** With A0=1, b0<=1/(8 C), the genuine
   bound at height one is

       C (b0^2+sigma+2^7 eta) + 2 rho.

   Here eta includes the full Q160 forward cost on the
   expanded size. At a1=1/(8 C), C b0^2<=a1/8; choosing
   C sigma<=a1/8, C 2^7 eta<=a1/8, 2 rho<=a1/8 fits
   with slack. The arbitrary bound remains <=1+b0+sigma.
   The signed list has length three, not a product over
   copies. At higher heights the verified height-one honest
   channel is exact and the true difference bound pointwise
   on all original M-inputs. Subsequent applications can
   condition on those inputs as before.

## Pricing and conclusion

The vote repetition has L^256<=1025^256 T^(1/8). For the
R addressed reads, precompose controls with (j,x XOR a_j)
before restriction to the frame representatives. The same
map applies over I. The outer majority and all R copies
give only poly(n) overhead. Parent clear reading uses the
original G and two factor scans. The global options remain
<=poly(n) M/T^(3/8) and the per-group options <=poly(n) T^(3/8).
Since g_*/r_*=1/t<=T^(-3/4), both give the claimed weaker
2^(h-v/8+o(n)) scalar budget. The conditional xi and eps,
label accounting, exact finite conventions and separate outer
dependencies of Q161 are unchanged.

**Verdict:** repetition can be localized in the last honest
cycle. Only its designated overflow comparison is charged at
constant scale. The full verification discrepancy at the
parent is negligible, uniform in the parent, and occurs
before the signed argument. No new proof of the required
vote on the enlarged fair law is supplied.
