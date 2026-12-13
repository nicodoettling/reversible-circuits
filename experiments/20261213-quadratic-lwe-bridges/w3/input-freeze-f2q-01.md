# F2Q v1 • statement only

For review use these definitions, elementary arithmetic, group operations and finite probability only. Prove, refute or isolate missing hypotheses. No claims about security outside the specified experiment.

## Fixed public ensemble

Use integers \(k\ge2,\ m=k^2,\ d=m^2,\ w=\lceil\log_2(4k)\rceil,\ q_0=2^w,\ D=q_0^5,\ M=q_0^6,\ N=q_0^d,\ n=dw\). All residues in \(\mathbb Z_h\) have representatives from 0 to \(h-1\). Point space \(V=\mathbb Z_{q_0}^d\), \(Re_i=e_{(i+1)\bmod d}\), symbols \((u,b)\in \mathbb Z_{q_0}\times\{0,1\}\) of equal weight send \(x\) to \(u e_0+(-1)^b R x\). Products act rightmost first. No setup. Use row-major vectors with zero-based entries.

Primary length \(L=d\lceil n^2/d\rceil=n^2\). Also consider \(L=rd\) for any uniformly polynomial-time computable polynomially bounded \(r=r(k)\ge2\) including other feasible lengths in a quadratic band under that convention. Target \(U\) is uniform over **all** ordered length-\(L\) literal identity words. No promise about internal endpoints, offsets or signs.

## Candidate law

Set \(Y_0=Y_r=0\in V\). Independently at each \(a=1,\ldots,r-1\) generate \(Y_a\) as follows.
Take independent uniform \(A\in \mathbb Z_M^{m\times k}, T\in\mathbb Z_M^{k\times m}\). Write \(B=AT\) over that ring and \(\rho(x)=\lfloor(x\bmod M)/D\rfloor\). For each \(i,j\), independently draw \(E_{ij}\) as a sum of \(m\) differences of pairs of independent fair bits, independent of \(A,T\). Compute
\[
  c_{ij}=\rho(B_{ij}+E_{ij})-\rho(B_{ij})\in \mathbb Z_{q_0}.
\]
In each column keep only the first \(k\) nonzero \(c_{ij}\) by increasing row index, keeping all if fewer. Replace the rest by zero. Write \(C\) for the resulting matrix and \(Y_a\) for the row-major flattening of \(\rho(B)+C\).

Independently draw \(b_0,\ldots,b_{L-2}\) as fair bits, set \(b_{L-1}\) to their parity and \(\sigma_t=(-1)^{\sum_{j<t} b_j}\). Emit symbols \((u_t,b_t)\) in increasing order for \(t=ad+l\), \(0\le a<r,\ 0\le l<d\), where \(u_t=\sigma_t (Y_{a+1,l}-Y_{a,l})\). No rejection. Comparators include the same emission rule on independent uniform internal \(Y_a\).

## Assumption and experiments

Assume decision LWE on the single challenge \((A,As+e)\) versus \((A,v)\) with \(A\) as above, \(s\) uniform on \(\mathbb Z_M^k\), \(v\) uniform on \(\mathbb Z_M^m\) and each \(e_i\) distributed as an \(E_{ij}\), all primitive draws independent. Advantage means absolute acceptance difference. Every uniform strict classical PPT given \(k\) and the challenge has negligible advantage in \(k\). No efficiency promise about recovering \(s\). The word observer sees \(k,L\), the public library and complete words only. Uniform strict classical PPT tests are defined on every batch size. Each call uses independent fresh randomness.

Use a uniform strict polynomial bit-time machine with fresh one-way iid fair bits on demand, irrevocable append-only complete symbols left to right, fixed public inputs, no advice, hidden setup, external storage, readable output or uncharged communication. Count **all** readable mutable information at every instant, including any preprocessing, retained randomness, positions, control, timing information used later and buffers. Public parameters and irrevocable output are free. Use an injective efficiently measured bit encoding with at most \(2^{s+1}-1\) configurations of length \(\le s\). Competitors return length \(L\) words on every tape and may err on identity. An unchanged competitor may separately be fed a polynomially long one-way tape computationally indistinguishable from fair bits, with no change to transitions, state measurement or access. This last comparison can exclude unseen coin-generator state. Keep redesign using a readable seed, free rewind or consulting output separate.

## Claims

1. The generated proper nonabelian permutation group, all feasible lengths, every endpoint count and every cut law of \(U\) can be determined exactly. The group is contained in \(A_N\) for the production parameters. The letters have clean reversible implementations and inverses at cost polynomial in \(n\). The uniform-\(Y_a\) comparator gives \(U\) exactly. The candidate runs in the machine model above with \(O(k^3\log k)\) bits at peak and gives identity on every tape, including carry overflow.
2. Write \(p=m[2^{-k}+(m^2/D)^{k+1}]\). For every positive computable polynomial call count \(Q=Q(k)\) in the strict PPT sense and every observer as above, there is a uniform strict PPT decision test giving
\[
 {\rm Adv}_{Q}\ \le\ 2^{\lceil\log_2((r-1)mQ)\rceil}{\rm Adv}_{\rm DLWE} + Q(r-1)p
\]
for the full public outputs against \(Q\) iid \(U\) words. Discuss whether asymptotic negligibility extends to arbitrary polynomially bounded \(Q\), early stopping or varying public lengths. The one-word TV is at least
\[
 1-\left(\frac{M^{2k^3}(1+2m)^{mk}}{q_0^d}\right)^{r-1}.
\]
3. For any cut after \(t\) complete symbols, \(d\le t\le L-d\), a competitor of output TV \(\delta\) from \(U\) using iid fair bits has probability at most \(2^{s+1}/(2q_0^d)+2\delta\) of holding at most \(s\) state bits there. Thus for negligible \(\delta\) it requires \(\Omega(k^4\log k)\) bits with overwhelming probability, including unchanged one-way tape substitutions as above. Analyze the bounds for non-exact identity, resource scope and possible generic PRG alternatives. Determine whether the sign action admits an additive explanation.
4. Include finite boundary controls with \(d=1,2,3\) and \(q_0=4\) independently of the production relation, \(r=0,1,2,3\) and infeasible lengths where applicable. These concern the group and uniform words only. One may also vary matrix parameters for tiny exact checks of the candidate mechanics, without making security assertions there.
