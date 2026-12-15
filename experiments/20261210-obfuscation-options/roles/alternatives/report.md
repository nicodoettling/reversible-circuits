# Alternatives: analytical worker report

Verdict: **keep exact restricted benchmarks; general local iO unresolved**.
Coordinator summary; the worker did not inspect repository or web sources.

## Exact full-group sweep

For a finite efficiently represented group G and literal word a1...aL=p,
sample independent uniform internal masks R1,...,R_(L-1), with R0=RL=1.
Output bi=R_(i-1)^-1 ai Ri. Products telescope. Each output with product p
determines its unique masks by Ri=ai^-1 R_(i-1) bi. Hence output is uniform
on the full-group length-L fiber and independent of the source factorization.
One left-to-right sweep of (u,v)->(uR,R^-1 v) implements it. This is a new
alphabet/kernel, not transposition heat bath. L=0/1 are singleton fibers when
feasible. GL(n,2) matrices give a polynomial representation and CNOT synthesis;
exact uniform sampling has expected polynomial time with ordinary random bits.

## Read-once group programs

For F(x)=A_(1,x1)...A_(L,xL), with fixed variable order and each variable used
once, equivalent group-valued programs are in the same internal-mask orbit.
Put P_i^A=A_(1,0)...A_(i,0), similarly for B, and
R_i=(P_i^A)^-1 P_i^B. All-zero equivalence gives RL=1; each single-one input
gives the other branch equation B_(i,b)=R_(i-1)^-1 A_(i,b) Ri. Uniform masks
therefore give the same distribution for equivalent programs. This assumes
equality of the entire group-valued output, not merely an acceptance bit.

With a repeated input, this fails: the two-level programs with branches I/I
at both levels and I/S at both levels, S a nonidentity involution, both output
identity on consistent inputs. Branch equality at the first level remains
visible after any shared left/right masks. Public mixed/inconsistent branch
evaluation can reveal information absent from the intended function. General
branching-program obfuscation is not obtained by the read-once result.

## Cryptographic architectures

- General iO supplies equal-size equivalent-source hiding under its full
  assumption bundle. Efficient postprocessing of the obfuscated output
  preserves security. A reversible local path from the original C to this
  output is an additional unproved property. Verifying an obfuscator execution
  using its coins is a different NP relation from checking local equivalence.
- Compute-and-compare or lockable obfuscation fits restricted validation
  functionality and a source-distribution condition. It does not cover
  arbitrary reversible programs just because they can be wrapped in a test.
- Zero knowledge can hide the witness of a bounded rewrite path. The public
  statement must not name the chosen secret source; a commitment or an OR
  statement can express the intended relation. The complete statement and
  circuit must already satisfy the desired origin-hiding condition.
- Garbling, randomized encoding and FHE need scrutiny of input-token and
  decryption interfaces. A selected-input encoding or secret input encoder
  does not give a reusable publicly executable program on all future inputs.
- LWE/LPN/noisy-code hardness needs a reduction that simulates the entire
  public gate list and verification data. Endpoint or seed hardness omits
  adjacency, multiplicity, rank, support and other syntax.

Literature leads were explicitly unverified in the worker: Jain--Lin--Sahai
2020/1003, Wichs--Zirdelis compute-and-compare, Goyal--Koppula--Waters lockable
obfuscation, Peikert--Shiehian NIZK, and reusable garbled circuits. The coordinator
uses only the primary-source claims actually checked in the main report.

Recommendation: use the exact linear/full-group sweep as a positive control,
the repeated-input example as a negative control, and keep certificate privacy
separate from public endpoint privacy.
