# Proof-blind adversarial reference report v1

This report is frozen before access to any candidate algorithm, proof, verdict, intake audit, or coordinator claim ledger. Its conclusions concern the definitions in `../common-model-v1.md` and the intrinsic tests below; they are not verdicts on unseen constructions. The role used the same model family as other workers, so later agreement is correlated review, not independent statistical confirmation.

## Scope, target, conventions and resources

Let d>=2, V=F_2^d and G=GL_d(F_2). A symbol is the exact pair (u,c), where u is a nonzero column, c a nonzero linear functional, and c(u)=0, representing T(u,c)=I+uc. Let S be this full fixed library and s=|S|. Products a_1...a_m act rightmost first. The reference target U(d,m) is uniform over the C_m identity words in S^m, whenever C_m>0. No Markov kernel or asymptotic mixing claim is implicit here.

The security parameter is d, not 2^d; explicit output requires Omega(m) symbol operations. All proposed adversarial tests operate on the succinct d-bit labels or d-by-d matrices in polynomial time in d,m and the number q of calls. Explicit matrices/group enumeration here are tiny reference computations only. The F experiment fixes S independently of randomness and asks about q independent target words. In K, the setup marginal is identical in both games, and target outputs are independent conditional on the same public key/library. Nonuniform advice, hidden secret reuse, expected exact sampling and strict bounded-random-bit PPT must be stated separately.

The authoritative blind inputs and hashes are in `blind-input-manifest-v1.json`. The generic sampler experiment workflow contains historical transposition/planted-mixture examples; this exposure is disclosed. No referenced historical experiment, source theorem or candidate artifact was opened. `HANDOFF.md`, project-map evidence and intake reports were intentionally not read because the saved blind assignment forbids them. No external sources were used or needed for these elementary derivations.

## Claim register

| ID | Statement | Status and dependencies |
|---|---|---|
| BR1 | Labels are unique, s=(2^d-1)(2^(d-1)-1), every symbol is an involution and S generates G. | proved below from elementary linear algebra |
| BR2 | C_0=1, C_1=0, C_2=s; d=2 permits precisely even lengths, while d>=3 permits 0 and every m>=2. | proved below; no density eligibility restriction |
| BR3 | C_3=2s(2^(d-1)-2), and an expected-polynomial exact uniform length-three reference exists for d>=3. | proved below using product classification; exact finite d3 check 84 |
| BR4 | Endpoint DP, completion-weight prefix law, uniform single-position marginals and stated exact event formulas. | proved below from counting; exact finite normalization checks |
| BR5 | GL2 m4 count27 and GL3 m0..12 counts and restricted-language references. | exact finite computation; independent arithmetic, not asymptotic evidence |
| BR6 | Always-paired or always-palindromic even-length outputs have an efficient test with advantage at least 1-(s/(2s-1))^floor(m/4). | proved below for m>=4; m2 correctly excluded |
| BR7 | Common fixed/image subspace dimensions survive Hurwitz and global conjugation. | proved below; distinguishability additionally requires a matched-target separation |
| BR8 | Correct single-call marginals need not imply correct repeated-call law; endpoint matching need not imply word-law matching. | refuted implications by explicit counterexamples below |
| BR9 | Conditioning and computational hybrids need actual normalization/resource arguments. | proved cautionary finite identities and counterexamples; no candidate-specific conclusion |
| BR10 | A general poly(d,m) computationally secure sampler follows from these references. | unresolved; no such implication is claimed |

## Elementary structure and boundary proofs

### BR1: exact labels and a succinct uniform symbol

Since c(u)=0, (uc)^2=u c(u)c=0, so T^2=I and T!=I. The nonzero rank-one map T-I has image exactly span(u); over F_2 this determines u uniquely. With u fixed, its coefficients determine c uniquely. Thus labels carry no redundant multiplicity. For each of 2^d-1 nonzero u, the annihilator u-perp has 2^(d-1)-1 nonzero c, proving s.

For i!=j the elementary row-addition matrix I+e_i e_j^* belongs to S. Gaussian elimination over F_2 uses row additions and swaps; a swap of rows i,j is three additions i+=j, j+=i, i+=j. Therefore S generates GL_d(F_2). No external generation theorem is a dependency.

An exact uniform symbol can be sampled by rejection-sampling a nonzero d-bit u, choosing a pivot u_j=1, choosing the other d-1 coordinates of c uniformly, solving c_j so that c(u)=0, and rejecting c=0. Each nonzero u has equal probability and each allowed c has equal probability. Each rejection loop has expected at most two trials. This is expected polynomial bit cost. It is not a strict worst-case fair-coin algorithm with exact target law: s is odd and greater than one, so exact probability 1/s is not dyadic. At m=2 the target is exactly the s equally likely words (a,a), already exhibiting this distinction. A bounded algorithm may allow negligible statistical error or a stronger random-integer primitive, but must say so.

### BR2: all exceptional lengths

The empty word is unique; a single nonidentity symbol cannot be identity. Two symbols multiply to identity iff equal, giving C_2=s. Even lengths are feasible by concatenating (a,a).

For d=2, the faithful action on the three nonzero vectors identifies G with S_3, and every transvection swaps two of those vectors. Hence odd lengths are impossible. The even-length count is 3^(m-1) for m>=2: on the three even permutations, two random transvections give probabilities 1/3 to each; multiplication by any independent even group element preserves that uniform law. Equivalently the two-step walk is uniform on A_3, so its identity probability stays 1/3. The code checks this formula through m=12 and directly enumerates only the 81 length-four words.

For d>=3 choose nonzero c and distinct nonzero u,v in ker(c), which is possible because its dimension is at least two. Then T(u,c) T(v,c)=T(u+v,c), and the three symbols T(u,c),T(v,c),T(u+v,c) are nonidentity with product I. Adding adjacent equal pairs gives every odd length >=3. Thus there is no empty fiber beyond m=1 in these dimensions. This is why transposition parity from the d2 model must not be imported into d>=3. As permutations of the full vector space, a transvection consists of 2^(d-2) disjoint swaps; this parity is even for d>=3.

### BR3: length-three exact count and sampler

Let a=T(u,c) and b=T(v,e). Their product minus I is u(c+c(v)e)+ve. If u,v are independent and c,e are independent, the covectors c+c(v)e,e are still independent, and this map has rank 2, so ab is not a transvection. Therefore ab is a transvection only if u=v or c=e. Conversely, when u=v, a!=b gives ab=T(u,c+e); when c=e, a!=b gives ab=T(u+v,c). If both coincide then a=b and ab=I, which cannot be the third symbol of a length-three identity word.

For each first symbol, there are 2^(d-1)-2 choices for a distinct second symbol with shared u and the same number with shared c. The classes are disjoint. The third symbol is then uniquely ab. This proves C_3=2s(2^(d-1)-2). In d=3 this is 84. It also supplies an exact U(d,3) reference: choose the first symbol uniformly, choose either class with probability 1/2, choose the second uniformly among the indicated distinct options, and output (a,b,ab). Sampling the extra nonzero distinct vector in a (d-1)-dimensional hyperplane uses expected at most two rejection trials once d>=3. This establishes only a short-length reference, not a general identity-word sampler.

## BR4: exact completion law and intrinsic observables

Define C_r(g)=#{(a_1,...,a_r) in S^r : a_1...a_r=g}, with C_0(I)=1 and zero elsewhere. Appending one symbol gives

    C_(r+1)(g) = sum_(a in S) C_r(g a),

because a^-1=a. In particular sum_g C_r(g)=s^r. Reversing words gives C_r(g)=C_r(g^-1). The full length-m target has normalization C_m=C_m(I).

For a specified prefix w of length l with product p, the exact U(d,m) probability of this prefix is C_(m-l)(p^-1)/C_m. Consequently

    Pr[prefix product=g] = C_l(g) C_(m-l)(g^-1) / C_m.

The remaining tail is uniform within its same-product fiber. An exact sequential bridge sampler would choose a next symbol with probability C_(r-1)((p a)^-1)/C_r(p^-1), where r symbols remain. This is a correct counting specification, but the explicit table in this implementation has |G|=product_(j=0)^(d-1)(2^d-2^j) states and s generators. It is exponential in d, not an available poly(d,m) reduction primitive.

Simultaneous conjugation permutes the symbols transitively: a basis adapted to a flag span(u) contained in ker(c) maps any label to any other. Conjugating each gate is a bijection of identity words. Therefore every individual position is exactly uniform on S, whenever the fiber is nonempty. Passing this test says little about correlations.

The following are exact formulas, with no mixing approximation:

* At a specified adjacent pair, equality has probability s C_(m-2)/C_m, by deleting that repeated pair. The expected number of equal adjacent pairs is (m-1) times that value.
* A prefix of length l is identity with probability C_l C_(m-l)/C_m. The expected number of internal returns is the sum over 1<=l<m.
* For even m, a literal palindrome has s^(m/2) possibilities, all identity; its target probability is s^(m/2)/C_m. The same count holds for the literal language a_1 a_1 a_2 a_2 ... . These are different events with the same cardinality.
* For any set A of allowed symbols, the probability that every gate belongs to A is C_m^A/C_m, where C_m^A is endpoint DP restricted to A.
* For a prescribed nonzero vector v, every gate fixes v iff c_i(v)=0 for each i. This is a restricted-symbol event. For a prescribed hyperplane H=ker(h), all displacement vectors lie in H iff h(u_i)=0. The implementation computes both for v=e1,h=e1^* and verifies their dual equality.
* The rank of a prefix p-I, hence its number 2^(d-rank(p-I)) of fixed vectors, follows directly from the completion-weighted prefix law. It can be evaluated without listing the 2^d vectors.

An arbitrary internal contiguous window can be moved to the front by cyclic rotation of an identity word, which is a bijection preserving identity; hence its product has the same conjugacy-invariant statistics as a prefix of the same length. Literal unrotated product distributions also follow from this bijection. No independence of separated windows is claimed.

## BR5: finite reference results and reproducibility

The single reserved job R3-BLIND-REF-01 used `/usr/bin/python3` 3.12.3, standard library only, commit 001efa21065729c8ce5a723ec1b2fc74964b01cb, no random seed because the computation is deterministic. The exact bounded argv and full stdout/stderr/exit 0 receipt are saved in `job-receipt-r3-blind-ref-01-v1.json`. Cap 60 seconds/1 GiB; measured helper wall time 0.193 seconds; script 0.169 seconds. Detailed output was atomically published to `blind_reference_raw_v1.json`. The code uses independent column-matrix arithmetic, enumerates the 2^(d^2) possible matrices only for d2,d3, filters by rank, and verifies generator closure, involutions, label uniqueness, composition on every vector, inverse symmetry, sum-of-counts normalization and prefix normalization. No legacy arithmetic was imported. No GL3 literal word enumeration occurred.

| d | library size | group order | C_2 | C_3 | C_4 | C_5 | C_6 |
|---|---:|---:|---:|---:|---:|---:|---:|
|2|3|6|3|0|27|0|243|
|3|21|168|21|84|1953|26040|548541|

For d3 the subsequent counts C_7..C_12 are 10808364,226990953,4732175280,99375818661,2085196927044,43789136707953. Full endpoint counts, labels, matrices and finite diagnostics are in raw JSON.

| Target | first two equal | at least one adjacent equality | literal palindrome (even m) | midpoint identity | every gate fixes prescribed e1 |
|---|---:|---:|---:|---:|---:|
|U(2,4)|1/3|5/9|1/3|1/3|1/27|
|U(2,6)|1/3|73/81|1/9|0|1/243|
|U(3,3)|0|0|n/a|0|2/7|
|U(3,4)|7/31|41/93|7/31|7/31|107/651|
|U(3,5)|21/310|81/310|n/a|21/310|20/217|
|U(3,6)|651/8707|7333/26121|147/8707|112/8707|7523/182847|

The adjacent-avoidance calculation is a finite DP on endpoint and last symbol, rather than a scan of all words. These diagnostics are exact finite facts. Neither a mismatch nor a match at fixed d proves an asymptotic cryptographic claim by itself. A symbolic asymptotic attack is separately required, such as BR6.

## BR6: unconditional syntax attack with a uniform asymptotic bound

For m=4, the identity languages aabb and abba each have s^2 words and intersect in the s words aaaa. Thus C_4>=2s^2-s. If m=4k+2r is even with r in{0,1}, concatenating k arbitrary length-four bridges and r arbitrary doubled symbols gives an injective family of C_4^k s^r identity words. Hence

    s^(m/2)/C_m <= (s^2/C_4)^k <= (s/(2s-1))^k.

Any sampler whose output always lies in one of the two literal languages counted in BR4 is therefore distinguishable by that language-membership test with advantage at least 1-(s/(2s-1))^floor(m/4), for every feasible even m>=4. The test uses polynomial time and a single call; for s>=3 the null probability is at most (3/5)^floor(m/4). This covers arbitrary even length regimes, including m polynomial in d. It does not apply after a transformation that destroys the tested syntax, and it correctly gives no distinction at m=2, where both languages are the entire target. A general scrambling claim must be tested on the actual transformed output.

## BR7: subgroup and linear invariants

A Hurwitz replacement (a,b)->(b,b^-1 a b) leaves the generated subgroup exactly unchanged; both old generators are expressible in the new pair and conversely. Thus its common fixed subspace is unchanged. For transvections that subspace is the intersection of ker(c_i), with dimension d-rank{c_i}. It is computable by Gaussian elimination on the labels.

Let W=span{u_i}. Each generator preserves W, and its image displacement lies in W. Therefore every group word has displacement in W; conversely each u_i lies in the displacement image of its generator. Thus W is precisely the sum of all subgroup displacement images and is a generated-subgroup invariant. Its dimension rank{u_i} survives Hurwitz. Global conjugation maps these subspaces isomorphically, preserving dimensions. A construction confined to a known conjugacy class of such invariants can therefore be tested against the matched target using polynomial-time rank computations.

This is a test template, not a universal rejection rule: if m<d, a common fixed subspace is unavoidable for every m-gate word, so its mere existence is not distinguishing. The target distribution of the dimension, or a justified event bound, must be used. Prescribed-vector target probabilities in BR5 are useful finite checks but do not equal the probability of existence of any common fixed vector. Hidden subspaces can often be recovered by solving the same linear equations; secrecy of their chosen basis does not remove this invariant.

## BR8: repeated calls and endpoint-only claims

### Individual exact marginals do not ensure the repeated-call game

For the full fixed library, take m=2. Setup chooses a uniform secret symbol a once and publishes the unchanged full library; every subsequent call outputs (a,a). Each individual call has exactly U(d,2). Two actual calls are always identical. Two independent target calls are identical with probability 1/s. Equality distinguishes with advantage 1-1/s in polynomial time. This is a complete counterexample to the marginal-to-repeated-law implication, and is valid even though identity, length, public-library marginal and single-call uniformity are perfect.

If an online sampler merely selects from a precomputed batch of B words, then B+1 calls necessarily repeat, whereas independent U(d,m) calls repeat with probability at most B(B+1)/(2C_m). For B polynomial and C_m much larger than B^2, this is a polynomial repeated-call attack. This argument applies to an actual finite output batch of size B; a compact generative algorithm does not automatically have such a small support.

### Correct endpoint does not identify a word distribution

All length-four paired words aabb have identity endpoint, yet BR6 distinguishes their law from uniform bridges. More generally, let a recipe sample an iid uniform prefix of length l and then a uniform length-k tail conditioned to cancel its endpoint. For a complete word with prefix product p, its mass is

    1 / (s^l C_k(p^-1)),

provided all relevant completion fibers are nonempty. The true uniform bridge mass is 1/C_(l+k). Therefore this recipe is exact only if the completion counts are constant over the reachable prefixes. A deterministic choice of one correcting tail introduces an additional within-fiber support restriction even if the endpoint distribution was correct. These are exact counting obstructions, not claims that every correction method fails. A valid method can deliberately apply the required prefix weights and uniform completion law.

## BR9: conditioning and reduction obligations

If two ambient laws P,Q have total variation at most epsilon and E has Q-mass delta>0 and positive P-mass, then for every A contained in E,

    |P(A)/P(E)-Q(A)/Q(E)| <= 2 epsilon/delta.

This follows by adding and subtracting P(A)/Q(E), then bounding the numerator difference and normalization difference by epsilon. The division by delta cannot be silently omitted. A finite example makes the obstruction sharp in scale: give Q total mass delta on E, split equally between two points, and move all of that mass within E to one point for P. Ambient TV is delta/2, while conditional TV is 1/2. Rare bridge conditioning can thus magnify a small ambient error. An efficient event predicate does not make rejection polynomial unless its acceptance probability or another conditional-sampling mechanism is controlled.

Uniform computational hybrids involving an ideal U(d,m) sibling must actually generate the other samples needed by the reduction, or establish a theorem avoiding that primitive. The tiny endpoint-DP routine here is exponential in d and does not discharge that obligation. In fixed-library F, a nonuniform proof may sometimes hardwire polynomially many reference words and an averaging-selected hybrid index; that changes the declared adversary/reduction model and must be made explicit. In K, reference siblings are conditional on the input pk, so hardwiring one fixed-key sample does not generally provide a sampler for arbitrary challenge keys. None of these observations alone refutes a carefully stated nonuniform reduction.

No sequential product estimate is used in this blind report. The probability workflow's CP-1 cached-prefix example was read as a mandatory future regression. If a released proof multiplies marginal bounds, claims local independence survives a selected branch, or caches a hidden reference, its exact filtration, support restriction and normalization must be inspected and CP-1 reproduced under a reserved job if relevant. Marginal bounds alone have no such certification.

## Blind verdict and first unproved obligation

**Verdict: keep the exact reference suite and attack templates.** BR1--BR4 and BR6--BR9 have elementary proofs or explicit counterexamples at the scoped statements above; BR5 is an exact finite calculation with a narrow independent representation check. No candidate receives a verdict while unseen, and no asymptotic mixing or computational security claim is inferred.

For a general construction, the first missing obligation remains: give a fully executable sampler in a declared admitted length regime, with polynomial bit cost in d,m, and prove its q-call law computationally indistinguishable from q independent same-library uniform identity words under an explicit noncircular assumption and implementable reduction. Identity alone, endpoint pseudorandomness, a hidden invariant, or correct individual marginals cannot substitute for that obligation.

After blind freeze, inspect only coordinator-released frozen algorithms and exact versions. Run the attack templates on their actual output laws, preserve distinct nonblind reports, and retain negative/minority findings. Any computation requires a fresh coordinator reservation. This report and its exposure manifest are immutable.
