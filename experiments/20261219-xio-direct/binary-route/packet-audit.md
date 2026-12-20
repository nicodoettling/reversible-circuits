# Q65 audit

20 December 2026. **Keep; no blocking gap found.** Desk review of
[Q65](../packet-code.md) and its voting/price handoff to
[Q66](../average-issuer.md), following the [checkpoint](packet-audit-checkpoint.md).
Unconditional coding claim only; not a certification of a publisher.

**Dimensions (Q65:56-122).** Write r=ceil(log2(n+2))^2 (square
the integer) to avoid a real rounding issue and ambiguity with
log2((n+2)^2). The proof needs r of order log^2 n. Use t>=1
(automatic eventually). The shift potential has log expectation
<=log(2T)+d lambda^2/2 < 3d lambda^2/4, using d lambda^2>=16(m+1)
and natural logs. Repetitions are fine: average shifts with their
multiplicities; a group missed by all has deviation g, giving
missed mass <=lambda^2(1-g)/g. In the actual binary code repeated
input positions combine by XOR; support is still <=D=d^2. The
assigned bit refers to a particular interpolation node, not an XOR
of copies. Since log2 q=r+O(log n), log2(q^(t+1)/D) is
O(r+t log n)=o(n), as required.

**Anchor and stronger vote (Q65:124-177).** Fix the request and
the entire received word before y. Off y=x0 each line has q-1
equally likely anchors. Canonical direction, listing order and Q
tie choices must ignore the nonzero parameter a0. Neither the
anchor value nor an earlier vote using this location may be
conditioned on here. Common locations give marginal guarantees,
not independent votes across packets. Q66 draws fresh locations
across trials and fixes the assignment independently.

In fact, for any such received ensemble of mean packet correlation
c, the unconditional probabilities satisfy

    p_plus >= c - 9 rho/32,          p_minus <= rho/32.

Indeed b0/q<=9 rho/1024. On a line where Q(z,f(z)) is nonzero
as a polynomial, at most b0 positions list the truth, so its
mean sign C is <=rho/4+b0/q. On a polynomial-root line the
conditional correct probability is >=1-b0/(q-1). In both cases
it is >=C-rho/4-b0/q, and wrong probability <=b0/(q-1).
Average first conditionally on the word: lines give x0 mass 1/q
and spread the rest uniformly, losing <=2/q. Abstention at x0
costs <=q^(-t). Now use 3/q<=3 rho/1024 and average over words.
This proves Q65's rates and bypasses packet thresholding in Q66:173-193.
At c>=2 rho it gives E 2^(-V)<=1-53 rho/64. Thus even
K=ceil((2/rho) log2(64P)) suffices there; with (66.2) at this K,
1/(16 C K)<=delta/(512 C) and C>P leave the earlier slack intact.

**Repeated roots (Q65:179-217).** The monic factor argument is
valid over E=F[u]/u^L0, including nilpotents. Modulo (w-g0)^j,
every surviving term of w^L1 contains >=L1-j+1>=L0 powers of
g0, hence vanishes. The extra truncation therefore cannot create
a nonzero multiple of w-degree <j. Only the monic answer is
unique, not its multiplier. For e the two-part of j, the coefficient
at w^(j-e) is (j/e)g0^e=g0^e, even for j=e; eH<L0 prevents
truncation. Zero specialization abstains. No ordinary derivative
or separability assumption is needed.

**Physical cost (Q65:219-237; Q66:209-234).** There are q^2
logical bit probes on one normalized line, independent of all
returned values. Pad dummy probes on equality. L0,L1=O(q), so
both systems have poly(q,n) binary dimensions. The parallel prefix
rank and basis-deletion tests use [project Section 2](project.md)
at depth O(log^2(q n)); balanced field operations, counts and
parallel multiplicity choices preserve polylog(n) depth. Even
4^depth literal copies cost 2^o(n). Precompose each public control
with its fixed probe map. Put the T anchor flags and capped direct
exceptions in separate disjoint scans, not inside every base
letter. Including s-bit anchors and K trials gives precisely
2^o(n)[M^(1-gamma)+M^(1-alpha)] in Q66's control convention.
No tests or experiments performed.
